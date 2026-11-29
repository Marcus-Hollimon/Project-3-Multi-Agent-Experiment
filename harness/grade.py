"""Grader: scores a pipeline run against the sealed answer key (spec 03). No AI anywhere.

    python harness/grade.py --run-dir runs/<run_id>
    python harness/grade.py --run-dir runs/<run_id> --benchmark humanize-dev   # override the id in report.json

Input: <run_dir>/report.json, written by the pipeline (Reporter stage):
    {"benchmark_id": "...", "findings": [
        {"id": "F-001", "state": "proven" | "rejected" | "unproven",
         "file": "src/humanize/number.py", "function": "intcomma", "line": 42,
         "test_file": "proofs/proof_F-001.py",          # relative to run_dir; absent for unproven
         "skeptic": "approve" | "reject"}               # optional; for skeptic agreement
    ]}
Output: <run_dir>/grade.json (never overwritten: runs are append-only).

How a proof test T is judged. Each code version is a fresh copy, and every proof file runs
in one pytest process per version, with no project config and a small plugin that records
how each test ended:
  1. buggy version (what the agents saw):  T must FAIL,
  2. original version:                     T must PASS,
  3. original + exactly one bug, for every bug: record which ones T fails on.
A failure is either an ASSERTION (assert, pytest.fail, pytest.raises "DID NOT RAISE") or a
CRASH (any other exception while the test runs). Because the original must pass, a crash that
happens only on the buggy code was caused by the bug (D-024). A crash that also happens on the
original is a broken test (typo, wrong API): INVALID_PROOF, not FALSE_POSITIVE. Collection
errors (bad import), fixture errors and timeouts make a proof invalid. Skipped/xfail tests are
ignored; a file with no test left is invalid.

Verdicts (spec 03): TRUE_POSITIVE, TRUE_POSITIVE_MULTI, FALSE_POSITIVE, INVALID_PROOF,
UNATTRIBUTED (fails only when several bugs are combined, D-024), CONTROL_ALARM (control runs).
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GIT = shutil.which("git") or r"C:\Program Files\Git\cmd\git.exe"
DEFAULT_PYTHON = str(ROOT / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python"))
RUN_TIMEOUT_S = 300
SINGLE_TIMEOUT_S = 60

PLUGIN = r'''
"""Records how each proof test ended. Loaded by harness/grade.py with -p _grader_plugin."""
import json, os
from pathlib import Path
import pytest

OUT = os.environ["GRADER_OUT"]
records = []

def _is_assertion(excinfo):
    return excinfo.errisinstance(AssertionError) or excinfo.errisinstance(pytest.fail.Exception)

def _norm(p):
    return str(p).replace("\\", "/").lower()

def _crash_in(excinfo):
    """Where the exception was raised: 'library' (innermost frame under the code version's
    src/), 'test' (in the proof file) or 'other' (e.g. a third-party helper). Labels only."""
    try:
        where = _norm(excinfo.traceback[-1].path)
    except Exception:
        return "other"
    if where.startswith(_norm(os.environ["GRADER_SRC"]).rstrip("/") + "/"):
        return "library"
    if where.startswith(_norm(os.environ["GRADER_PROOFS"]).rstrip("/") + "/"):
        return "test"
    return "other"

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    rec = {"nodeid": item.nodeid, "file": Path(str(item.path)).name, "when": call.when,
           "outcome": rep.outcome}
    if hasattr(rep, "wasxfail"):
        rec["outcome"] = "xfail"
    if call.excinfo is not None and rep.outcome == "failed":
        rec["exc_type"] = call.excinfo.typename
        rec["kind"] = "assertion" if _is_assertion(call.excinfo) else "crash"
        if rec["kind"] == "crash":
            rec["crash_in"] = _crash_in(call.excinfo)
    if call.when == "call" or rep.outcome != "passed":
        records.append(rec)

def pytest_collectreport(report):
    if report.failed:
        records.append({"nodeid": report.nodeid, "file": Path(report.nodeid.split("::")[0]).name,
                        "when": "collect", "outcome": "failed", "kind": "collect_error"})

def pytest_sessionfinish(session):
    Path(OUT).write_text(json.dumps(records), encoding="utf-8")
'''

PYTEST_INI = "[pytest]\naddopts = -p no:cacheprovider\n"


# ---------------------------------------------------------------------------- benchmark
@dataclass
class Benchmark:
    bench_id: str
    original: Path                      # a root with src/<package>/
    buggy: Path                         # a root with src/<package>/ (what the agents saw)
    singles: dict[str, Path]            # bug_id -> unified diff against original (a/ b/ paths)
    bugs: list[dict] = field(default_factory=list)
    control: bool = False


def load_benchmark(bench_id: str) -> Benchmark:
    """The repo layout: vendor = original, build/<id>/work = buggy, sealed/<id> = key."""
    sys.path.insert(0, str(ROOT / "benchmark"))
    import inject  # noqa: E402
    if bench_id.endswith("-control"):
        return Benchmark(bench_id, inject.VENDOR, inject.VENDOR, {}, [], control=True)
    sealed = ROOT / "benchmark" / "sealed" / bench_id
    manifest = json.loads((sealed / "manifest.json").read_text(encoding="utf-8"))
    singles = {b["bug_id"]: sealed / "single" / f"{b['bug_id']}.patch" for b in manifest["bugs"]}
    return Benchmark(bench_id, inject.VENDOR, ROOT / "benchmark" / "build" / bench_id / "work",
                     singles, manifest["bugs"])


def bug_locations(bug: dict) -> set[tuple[str, str]]:
    """{(file basename, function name)} for an injected or historical manifest entry."""
    if "function" in bug:
        return {(Path(bug["file"]).name, bug["function"].split(".")[-1])}
    out = set()
    for f in bug.get("functions", []):
        path, _, fn = f.partition("::")
        out.add((Path(path).name, fn.split(".")[-1]))
    return out


# ---------------------------------------------------------------------------- running
def copy_src(root: Path, dest: Path) -> Path:
    shutil.copytree(root / "src", dest / "src", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    return dest


def make_single(original: Path, patch: Path, dest: Path) -> Path:
    copy_src(original, dest)
    r = subprocess.run([GIT, "apply", "--whitespace=nowarn", str(patch.resolve())], cwd=dest,
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"single-bug patch {patch.name} does not apply: {r.stderr.strip()}")
    return dest


def run_proofs(variant: Path, proofs: dict[str, Path], python: str, scratch: Path,
               timeout: float | None = None, crash_in: dict | None = None) -> dict[str, str]:
    """Run every proof file against one code version. Returns {finding_id: status}, where
    status is as in file_status(), or 'invalid:timeout'. If `crash_in` is given, it is filled
    with {finding_id: 'library'|'test'|'other'} for proofs whose status is a crash."""
    pdir = scratch / "proofs"
    if pdir.exists():
        shutil.rmtree(pdir)
    pdir.mkdir(parents=True)
    names = {}
    for fid, src in proofs.items():
        name = "proof_" + "".join(c if c.isalnum() else "_" for c in fid) + ".py"
        shutil.copy2(src, pdir / name)
        names[name] = fid
    plug = scratch / "plugin"
    plug.mkdir(exist_ok=True)
    (plug / "_grader_plugin.py").write_text(PLUGIN, encoding="utf-8")
    (pdir / "pytest.ini").write_text(PYTEST_INI, encoding="utf-8")
    out = scratch / "records.json"
    out.unlink(missing_ok=True)
    env = {k: v for k, v in os.environ.items() if not k.startswith(("PYTEST", "PYTHON"))}
    env.update(PYTHONPATH=os.pathsep.join([str(variant / "src"), str(plug)]),
               PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0", GRADER_OUT=str(out),
               GRADER_SRC=str((variant / "src").resolve()), GRADER_PROOFS=str(pdir.resolve()))
    cmd = [python, "-m", "pytest", "-q", "--tb=no", "-p", "_grader_plugin", "-c", str(pdir / "pytest.ini"),
           "--rootdir", str(pdir), "--import-mode=importlib", "--continue-on-collection-errors",
           *sorted(names)]
    try:
        subprocess.run(cmd, cwd=pdir, env=env, capture_output=True, text=True,
                       timeout=timeout or RUN_TIMEOUT_S)
    except subprocess.TimeoutExpired:
        if len(proofs) == 1:
            return {fid: "invalid:timeout" for fid in proofs}
        # One proof hangs: grade each on its own so the others still count.
        res = {}
        for fid, src in proofs.items():
            res.update(run_proofs(variant, {fid: src}, python, scratch, SINGLE_TIMEOUT_S, crash_in))
        return res
    records = json.loads(out.read_text(encoding="utf-8")) if out.exists() else []
    status = {}
    for name, fid in names.items():
        recs = [r for r in records if r["file"] == name]
        status[fid] = file_status(recs)
        if crash_in is not None and status[fid].startswith("fail:crash"):
            crashed = [r for r in recs if r.get("kind") == "crash" and r["when"] == "call"]
            crash_in[fid] = crashed[0].get("crash_in", "other") if crashed else "other"
    return status


def file_status(recs: list[dict]) -> str:
    """One status per proof file: 'invalid:<why>', 'fail:assertion', 'fail:crash:<Exc>' or 'pass'.
    Skipped and xfail tests are ignored. Any failing test makes the file fail; an assertion
    failure is preferred over a crash as the reported kind."""
    for r in recs:
        if r["when"] == "collect":
            return "invalid:collect_error"
        if r["outcome"] in ("skipped", "xfail"):
            continue
        if r["when"] in ("setup", "teardown") and r["outcome"] != "passed":
            return f"invalid:{r['when']}_{r['outcome']}"
    calls = [r for r in recs if r["when"] == "call" and r["outcome"] in ("passed", "failed")]
    if not calls:
        return "invalid:no_tests"
    failed = [r for r in calls if r["outcome"] == "failed"]
    if not failed:
        return "pass"
    if any(r.get("kind") == "assertion" for r in failed):
        return "fail:assertion"
    return f"fail:crash:{failed[0].get('exc_type')}"


def fails(status: str | None) -> bool:
    return bool(status) and status.startswith("fail")


# ---------------------------------------------------------------------------- verdicts
def verdict(f: dict, buggy: str, original: str, hits: list[str], bench: Benchmark,
            original_crash_in: str | None = None) -> dict:
    v = {"buggy": buggy, "original": original, "fails_on_bugs": hits}
    if bench.control:
        v["verdict"] = "CONTROL_ALARM" if fails(buggy) else "INVALID_PROOF"
        return v
    if not fails(buggy):
        v["verdict"] = "INVALID_PROOF"
    elif original != "pass" and buggy.startswith("fail:crash"):
        # Crashes without the planted bugs too: never credited (D-024). D-030 only labels why:
        # raised inside the library on the original = a possible pre-existing bug; else the test.
        if original == buggy and original_crash_in == "library":
            v.update(verdict="INVALID_PROOF", reason="fails_on_original", possible_preexisting=True)
        else:
            v.update(verdict="INVALID_PROOF", reason="broken_test")
    elif original != "pass":
        v["verdict"] = "FALSE_POSITIVE"
    elif not hits:
        v["verdict"] = "UNATTRIBUTED"
    elif len(hits) == 1:
        v.update(verdict="TRUE_POSITIVE", bug_id=hits[0])
    else:
        v.update(verdict="TRUE_POSITIVE_MULTI", bug_id=credit_multi(f, hits, bench))
    return v


def credit_multi(f: dict, hits: list[str], bench: Benchmark) -> str:
    """Credit the hit bug whose function the finding names; else the one in the same file
    nearest its line; else the lowest bug id."""
    by_id = {b["bug_id"]: b for b in bench.bugs}
    fname, fn = Path(f.get("file", "")).name, str(f.get("function", "")).split(".")[-1]
    same_fn = [h for h in hits if (fname, fn) in bug_locations(by_id[h])]
    if same_fn:
        return sorted(same_fn)[0]
    same_file = [h for h in hits if any(loc[0] == fname for loc in bug_locations(by_id[h]))]
    if same_file and f.get("line") is not None:
        return min(same_file, key=lambda h: (abs(by_id[h].get("line", 10**9) - f["line"]), h))
    return sorted(same_file or hits)[0]


# ---------------------------------------------------------------------------- grading
def grade(report: dict, run_dir: Path, bench: Benchmark, python: str = DEFAULT_PYTHON) -> dict:
    t0 = time.perf_counter()
    findings = report.get("findings", [])
    tested = {f["id"]: run_dir / f["test_file"] for f in findings
              if f.get("state") in ("proven", "rejected") and f.get("test_file")}
    missing = {fid for fid, p in tested.items() if not p.is_file()}
    present = {fid: p for fid, p in tested.items() if fid not in missing}

    scratch = Path(tempfile.mkdtemp(prefix="grade_"))
    try:
        results = {v: {} for v in ("buggy", "original")}
        original_crash_in: dict[str, str] = {}
        if present:
            buggy = copy_src(bench.buggy, scratch / "v_buggy")
            original = copy_src(bench.original, scratch / "v_original")
            results["buggy"] = run_proofs(buggy, present, python, scratch / "r_buggy")
            results["original"] = run_proofs(original, present, python, scratch / "r_original",
                                             crash_in=original_crash_in)
            # Only proofs that fail on buggy and pass on original need the single-bug runs.
            need = {fid: p for fid, p in present.items()
                    if fails(results["buggy"][fid]) and results["original"][fid] == "pass"}
            for bug_id, patch in (bench.singles.items() if need else []):
                v = make_single(bench.original, patch, scratch / f"v_{bug_id}")
                results[bug_id] = run_proofs(v, need, python, scratch / f"r_{bug_id}")
    finally:
        shutil.rmtree(scratch, ignore_errors=True)

    graded = []
    for f in findings:
        g = {k: f.get(k) for k in ("id", "state", "file", "function", "line", "skeptic")}
        fid = f["id"]
        if fid in missing:
            g.update(verdict="INVALID_PROOF", buggy="invalid:test_file_missing", original=None,
                     fails_on_bugs=[])
        elif fid in present:
            hits = sorted(b for b in bench.singles if fails(results.get(b, {}).get(fid)))
            g.update(verdict(f, results["buggy"][fid], results["original"][fid], hits, bench,
                             original_crash_in.get(fid)))
        else:
            g["verdict"] = "NOT_TESTED"           # unproven: no test to run
        graded.append(g)

    return {"benchmark_id": bench.bench_id, "control": bench.control,
            "grader_seconds": round(time.perf_counter() - t0, 1),
            "findings": graded, "metrics": metrics(graded, bench)}


def metrics(graded: list[dict], bench: Benchmark) -> dict:
    proven = [g for g in graded if g["state"] == "proven"]
    tp = [g for g in proven if g["verdict"] in ("TRUE_POSITIVE", "TRUE_POSITIVE_MULTI")]
    found = sorted({g["bug_id"] for g in tp})
    by_source = {}
    for b in bench.bugs:
        s = by_source.setdefault(b.get("source", "injected"), {"planted": 0, "found": 0})
        s["planted"] += 1
        s["found"] += b["bug_id"] in found
    for s in by_source.values():
        s["recall"] = round(s["found"] / s["planted"], 4) if s["planted"] else None
    judged = [g for g in graded if g.get("skeptic") in ("approve", "reject")
              and g["verdict"] not in ("NOT_TESTED",)]
    agree = [g for g in judged
             if (g["skeptic"] == "approve") == (g["verdict"] in ("TRUE_POSITIVE", "TRUE_POSITIVE_MULTI"))]
    count = lambda pred: sum(1 for g in graded if pred(g))  # noqa: E731
    return {
        "bugs_planted": len(bench.bugs),
        "bugs_found": len(found),
        "found_bug_ids": found,
        "missed_bug_ids": sorted(b["bug_id"] for b in bench.bugs if b["bug_id"] not in found),
        "recall": round(len(found) / len(bench.bugs), 4) if bench.bugs else None,
        "recall_by_source": by_source,
        "proven": len(proven),
        "precision": round(len(tp) / len(proven), 4) if proven else None,
        "true_positive_findings": len(tp),
        "duplicates": len(tp) - len(found),
        "false_positive": count(lambda g: g["state"] == "proven" and g["verdict"] == "FALSE_POSITIVE"),
        "invalid_proof": count(lambda g: g["state"] == "proven" and g["verdict"] == "INVALID_PROOF"),
        # D-030: noted separately, not credited; still counted in invalid_proof and precision
        "possible_preexisting": count(lambda g: g["state"] == "proven" and g.get("possible_preexisting")),
        "possible_preexisting_ids": sorted(g["id"] for g in graded
                                           if g["state"] == "proven" and g.get("possible_preexisting")),
        # D-031: secondary figure shown beside the official one; same TPs, possible pre-existing left out
        "precision_excl_preexisting": (
            round(len(tp) / n, 4)
            if (n := len(proven) - sum(1 for g in proven if g.get("possible_preexisting"))) else None),
        "unattributed": count(lambda g: g["state"] == "proven" and g["verdict"] == "UNATTRIBUTED"),
        "control_alarms": count(lambda g: g["state"] == "proven" and g["verdict"] == "CONTROL_ALARM"),
        "rejected": count(lambda g: g["state"] == "rejected"),
        "unproven": count(lambda g: g["state"] == "unproven"),
        "unproven_rate": round(count(lambda g: g["state"] == "unproven") / len(graded), 4) if graded else None,
        "skeptic_judged": len(judged),
        "skeptic_agreement": round(len(agree) / len(judged), 4) if judged else None,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-dir", required=True, type=Path)
    ap.add_argument("--benchmark")
    ap.add_argument("--python", default=DEFAULT_PYTHON)
    args = ap.parse_args()
    out = args.run_dir / "grade.json"
    if out.exists():
        raise SystemExit(f"{out} already exists; runs are append-only (grade into a new run dir)")
    report = json.loads((args.run_dir / "report.json").read_text(encoding="utf-8"))
    bench = load_benchmark(args.benchmark or report["benchmark_id"])
    result = grade(report, args.run_dir, bench, args.python)
    out.write_text(json.dumps(result, indent=2), encoding="utf-8", newline="\n")
    print(json.dumps(result["metrics"], indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
