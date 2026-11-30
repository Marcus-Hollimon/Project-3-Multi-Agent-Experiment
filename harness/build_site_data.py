"""Build the site's data files (site/public/data/*.json) from the repo. No AI; nothing hand-entered.

    python harness/build_site_data.py              # also runs the self-tests for the Validation page
    python harness/build_site_data.py --skip-tests # reuse the last validation.json

Sources: runs/ (every run, graded by script), benchmark/build/*/summary.json and benchmark/SEAL.txt,
agents/ (prompts and schemas), PROMPT_LOG.md, specs/DECISIONS.md, specs/ITERATIONS.md, and a pytest
run of the harness self-tests. The site never hard-codes a result number (spec 05).
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare  # noqa: E402
import overlap  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "public" / "data"
GIT = r"C:\Program Files\Git\cmd\git.exe" if sys.platform == "win32" else "git"
PY = str(ROOT / ".venv" / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python"))
REPO_URL = "https://github.com/Marcus-Hollimon/Project-3-Multi-Agent-Experiment"
DEV = "humanize-dev"


def j(p: Path):
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def git(*args: str) -> str:
    return subprocess.run([GIT, *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout.strip()


def write(name: str, data) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
    print(f"  {name}: {(OUT / name).stat().st_size // 1024} KB")


# ---------------------------------------------------------------------------- runs and findings
def runs_and_findings() -> tuple[list[dict], list[dict]]:
    runs, findings = [], []
    for d in sorted((ROOT / "runs").iterdir()):
        if not d.is_dir() or d.name.startswith("_"):
            continue
        cfg, st, u, g = j(d / "config.json"), j(d / "status.json"), j(d / "usage_summary.json"), j(d / "grade.json")
        if not cfg:
            continue
        cg = j(d / "claims_grade.json")
        relabel = j(d / "grade.relabel-D030.json")
        g = relabel or g
        runs.append({
            "id": d.name, "system": cfg["system"], "benchmark": cfg["benchmark"],
            "official": cfg["benchmark"] != DEV, "started": cfg.get("started"),
            "git_commit": cfg.get("git_commit"), "note": cfg.get("note", ""),
            "status": (st or {}).get("status"), "truncated": (st or {}).get("truncated"),
            "wall_seconds": (st or {}).get("wall_seconds"),
            "metrics": (g or {}).get("metrics"), "claims": {k: v for k, v in (cg or {}).items() if k != "rows"} or None,
            "usage": {"total": (u or {}).get("total"), "by_stage": (u or {}).get("by_stage"),
                      "by_role": (u or {}).get("by_role")},
            "url": f"{REPO_URL}/tree/main/runs/{d.name}",
        })
        pipe = {f["id"]: f for f in (j(d / "findings.json") or {}).get("findings", [])}
        for gf in (g or {}).get("findings", []):
            pf = pipe.get(gf["id"], {})
            cand = pf.get("candidate", {})
            test = d / "proofs" / f"{gf['id']}.py"
            findings.append({
                "run": d.name, "system": cfg["system"], "benchmark": cfg["benchmark"],
                "official": cfg["benchmark"] != DEV,
                **{k: gf.get(k) for k in ("id", "state", "file", "function", "line", "skeptic", "buggy",
                                          "original", "fails_on_bugs", "verdict", "bug_id", "reason",
                                          "possible_preexisting")},
                "description": pf.get("description") or cand.get("description"),
                "bug_class": cand.get("bug_class"), "hunter": cand.get("hunter"),
                "trigger_input": cand.get("trigger_input"), "expected": cand.get("expected"),
                "actual": cand.get("actual"), "contract_citation": cand.get("contract_citation"),
                "pipeline_reason": pf.get("reason"), "rounds": len(pf.get("rounds") or []),
                "test_code": test.read_text(encoding="utf-8") if test.is_file() else None,
            })
    return runs, findings


def featured(runs_dir: Path, findings: list[dict]) -> dict | None:
    """One true positive traced through every stage, for the 'story of a bug' visual."""
    for f in findings:
        if not (f["official"] and f["system"] == "multi-v2" and f["verdict"] == "TRUE_POSITIVE"):
            continue
        pf = next((x for x in (j(runs_dir / f["run"] / "findings.json") or {})["findings"] if x["id"] == f["id"]), None)
        rounds = (pf or {}).get("rounds") or []
        last = rounds[-1] if rounds else {}
        if not (last.get("skeptic") or {}).get("verdict") == "approve":
            continue
        return {**f, "proof_claim": (last.get("proof") or {}).get("claim"),
                "observed_failure": (last.get("proof") or {}).get("observed_failure"),
                "orchestrator_check": last.get("orchestrator_check"),
                "skeptic_reason": (last.get("skeptic") or {}).get("reason"),
                "merged_from": (pf.get("candidate") or {}).get("merged_from")}
    return None


# ---------------------------------------------------------------------------- benchmark
def benchmarks() -> dict:
    seal_text = (ROOT / "benchmark" / "SEAL.txt").read_text(encoding="utf-8")
    seal_commit = git("log", "--diff-filter=A", "--format=%H|%cI|%s", "--", "benchmark/SEAL.txt").splitlines()
    first_run = git("log", "--diff-filter=A", "--reverse", "--format=%H|%cI|%s", "--",
                    ":(glob)runs/*-humanize-*/config.json").splitlines()   # first agent run, not harness checks
    out = {"seal_txt": seal_text, "seal_commit": seal_commit[-1].split("|") if seal_commit else None,
           "first_run_commit": first_run[0].split("|") if first_run else None, "variants": []}
    reveal = git("log", "--diff-filter=A", "--reverse", "--format=%H|%cI|%s", "--", "benchmark/sealed").splitlines()
    out["reveal_commit"] = reveal[0].split("|") if reveal else None
    if reveal:   # the answer key is public: show it, and re-check the seal now
        v = subprocess.run([sys.executable, str(ROOT / "benchmark" / "seal.py"), "--verify"],
                           cwd=ROOT, capture_output=True, text=True)
        out["seal_verify"] = {"ok": v.returncode == 0, "output": v.stdout.strip()}
    for s in sorted((ROOT / "benchmark" / "build").glob("*/summary.json")):
        data = j(s)
        data.pop("examples", None)
        if data.get("control"):   # the unmodified library: no bugs, no key (D-039)
            out["control"] = {**data, "review": j(ROOT / "results" / "control_review.json")}
            continue
        if reveal:
            data["answer_key"] = answer_key(data["benchmark_id"])
        out["variants"].append(data)
    return out


def answer_key(benchmark: str) -> list[dict]:
    """Each planted bug, and how many official graded runs of each system proved it.
    Run sets match compare.summarize; the no-prover ablation proves nothing, so it has no column."""
    manifest = j(ROOT / "benchmark" / "sealed" / benchmark / "manifest.json")
    found: dict[str, dict[str, int]] = {}
    totals: dict[str, int] = {}
    for system, s in compare.summarize(benchmark).items():
        if system.endswith("-no-prover"):
            continue
        totals[system] = s["n"]
        for run in s["runs"]:
            g = j(ROOT / "runs" / run / "grade.relabel-D030.json") or j(ROOT / "runs" / run / "grade.json") or {}
            for b in (g.get("metrics") or {}).get("found_bug_ids", []):
                found.setdefault(b, {}).setdefault(system, 0)
                found[b][system] += 1
    rows = []
    for b in manifest["bugs"]:
        row = {"bug_id": b["bug_id"], "source": b["source"], "killing_tests": len(b.get("killed_by") or []),
               "found_by": found.get(b["bug_id"], {}), "runs": totals}
        if b["source"] == "injected":
            row.update(file=b["file"], function=b["function"], line=b["line"], kind=b["operator"],
                       original=b["original"].strip(), mutated=b["mutated"].strip())
        else:
            row.update(file=", ".join(b["files"]), function=", ".join(f.split("::")[-1] for f in b["functions"]),
                       kind=b["fix_subject"], upstream_commit=b["upstream_commit"], fix_date=b["fix_date"],
                       changed_lines=b["changed_lines"])
        rows.append(row)
    return rows


# ---------------------------------------------------------------------------- documents
def prompt_log() -> list[dict]:
    text = (ROOT / "PROMPT_LOG.md").read_text(encoding="utf-8")
    entries = []
    for chunk in re.split(r"\n## Entry ", text)[1:]:
        head, _, body = chunk.partition("\n")
        m = re.match(r"(\d+)\s+—\s+(\S+)\s+—\s+Phase:\s*(.*)", head)
        sections = {}
        for sec in re.split(r"\n### ", "\n" + body)[1:]:
            title, _, content = sec.partition("\n")
            sections[title.strip()] = content.strip().rstrip("-").strip()
        prompt = sections.get("Student prompt (verbatim)", "")
        prompt = "\n".join(l[2:] if l.startswith("> ") else (l[1:] if l.startswith(">") else l) for l in prompt.splitlines())
        decisions = next((v for k, v in sections.items() if k.startswith("Student decisions")), "")
        entries.append({"n": int(m.group(1)) if m else None, "date": m.group(2) if m else "",
                        "phase": m.group(3).strip() if m else head, "prompt": prompt.strip(),
                        "decisions": decisions, "did": sections.get("What Claude did", ""),
                        "response": sections.get("Claude's response (summary)", "")})
    return entries


def decisions() -> list[dict]:
    rows = []
    for line in (ROOT / "specs" / "DECISIONS.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("| D-"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if len(cells) > 6:
            cells = cells[:3] + [" | ".join(cells[3:-2])] + cells[-2:]
        if len(cells) == 6:
            rid, date, who, decision, options, reason = cells
            rows.append({"id": rid, "date": date, "who": who, "student": who.lower().startswith("student"),
                         "decision": decision, "options": options, "reason": reason})
    return rows


def agents() -> dict:
    prompts = {}
    for p in sorted((ROOT / "agents").glob("*.md")):
        role, version = p.stem.rsplit(".", 1)
        prompts.setdefault(role, {})[version] = p.read_text(encoding="utf-8")
    schemas = {p.stem: p.read_text(encoding="utf-8") for p in sorted((ROOT / "agents" / "schemas").glob("*.json"))}
    return {"prompts": prompts, "schemas": schemas}


def iterations() -> dict:
    return {"markdown": (ROOT / "specs" / "ITERATIONS.md").read_text(encoding="utf-8"),
            "dev": compare.summarize(DEV)}


def validation(skip: bool) -> dict:
    if skip and (OUT / "validation.json").is_file():
        return json.loads((OUT / "validation.json").read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as td:
        xml = Path(td) / "junit.xml"
        t0 = time.time()
        subprocess.run([PY, "-m", "pytest", "-q", "-p", "no:cacheprovider", f"--junitxml={xml}",
                        "harness/tests", "benchmark/test_seal.py", "benchmark/test_inject.py"],
                       cwd=ROOT, capture_output=True, text=True)
        tests = []
        for case in ET.parse(xml).getroot().iter("testcase"):
            failed = case.find("failure") is not None or case.find("error") is not None
            skipped = case.find("skipped") is not None
            tests.append({"file": case.get("classname", "").replace(".", "/") + ".py",
                          "name": case.get("name"), "seconds": float(case.get("time", 0)),
                          "outcome": "failed" if failed else ("skipped" if skipped else "passed")})
    return {"ran_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "git_commit": git("rev-parse", "HEAD"),
            "seconds": round(time.time() - t0, 1), "tests": tests,
            "command": "python -m pytest harness/tests benchmark/test_seal.py benchmark/test_inject.py"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-tests", action="store_true")
    a = ap.parse_args()
    runs, findings = runs_and_findings()
    official = sorted({r["benchmark"] for r in runs if r["official"]})
    print("writing", OUT)
    write("runs.json", runs)
    write("findings.json", findings)
    write("results.json", {"benchmarks": {b: compare.summarize(b) for b in official + [DEV]},
                           "official": official, "metrics": [{"key": k, "label": l} for k, l, _ in compare.METRICS],
                           "featured": featured(ROOT / "runs", findings)})
    write("benchmark.json", benchmarks())
    write("timeline.json", prompt_log())
    write("decisions.json", decisions())
    write("agents.json", agents())
    write("iterations.json", iterations())
    write("validation.json", validation(a.skip_tests))
    overlap.main()   # hunter overlap, scored against the revealed key (D-037)
    write("overlap.json", j(ROOT / "results" / "overlap.json"))
    # development tokens: results/dev_tokens.json is made by harness/dev_tokens.py from the local transcript (D-038)
    write("dev_tokens.json", j(ROOT / "results" / "dev_tokens.json"))
    write("meta.json", {"built_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "git_commit": git("rev-parse", "HEAD"),
                        "repo": REPO_URL})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
