"""Mine real historical bugs from humanize's git history (spec 02, "Source 1").

No AI is involved. For every commit reachable from the pinned tag 4.17.0 whose message
mentions "fix" or "bug" and that changes both library source and tests:
  1. take the commit's diff for library source files only (tests, docs and changelog excluded),
  2. reverse-apply it onto the pristine vendored 4.17.0 (`git apply -R`, exact context first,
     then reduced context). If it doesn't apply, the bug is discarded,
  3. run the 4.17.0 test suite on the result. Keep the bug only if
       - the suite runs (no import or collection errors),
       - at least one hidden test fails, and
       - at least one failing test is in a test file the fix commit itself touched
         (that test is the fix's regression test: the "held-out oracle"),
  4. find which functions the reverted lines fall in (AST of the original file),
  5. greedily combine kept bugs, newest first, with at most one bug per function, then check
     that the combined variant still imports and runs.

Usage:
  python benchmark/historical.py --repo <path to a humanize git clone with full history>
Outputs the same layout as inject.py: build/<id>/work, build/<id>/summary.json,
sealed/<id>/manifest.json, sealed/<id>/single/<bug>.patch, sealed/<id>/candidate_log.json.
"""

from __future__ import annotations

import argparse
import ast
import difflib
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inject  # noqa: E402  (fresh_copy, run_suite, VENDOR, ...)

GIT = shutil.which("git") or r"C:\Program Files\Git\cmd\git.exe"
TAG = "4.17.0"
SRC_RE = re.compile(r"^(?:src/)?humanize/([a-z_]+)\.py$")
MAX_CHANGED_LINES = 40  # keep bugs local; big refactors are not "a bug"


def git(repo: Path, *args: str) -> str:
    return subprocess.run([GIT, *args], cwd=repo, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", check=True).stdout


def candidate_commits(repo: Path) -> list[dict]:
    out = []
    log = git(repo, "log", "--no-merges", "-i", "--grep=fix", "--grep=bug",
              "--format=%H%x09%ad%x09%s", "--date=short", TAG)
    for line in log.splitlines():
        sha, date, subject = line.split("\t", 2)
        files = git(repo, "show", "--name-only", "--format=", sha).split()
        src = [f for f in files if SRC_RE.match(f) and not f.endswith(("_version.py", "__init__.py"))]
        tests = [f for f in files if f.startswith("tests/") and f.endswith(".py")]
        if src and tests:
            out.append({"sha": sha, "date": date, "subject": subject, "src": src, "tests": tests})
    return out


def src_patch(repo: Path, c: dict) -> str:
    """The fix's source-only diff, with old 'humanize/' paths mapped to the 4.17.0 'src/' layout."""
    diff = git(repo, "show", "--format=", "--no-color", "--no-ext-diff", c["sha"], "--", *c["src"])
    return re.sub(r"(^(?:---|\+\+\+) [ab]/|^diff --git a/| b/)humanize/", r"\1src/humanize/",
                  diff, flags=re.M)


def changed_lines(patch: str) -> int:
    return sum(1 for l in patch.splitlines()
               if (l.startswith("+") or l.startswith("-")) and not l.startswith(("+++", "---")))


def reverse_apply(lib: Path, patch: str) -> str | None:
    pf = lib / "_fix.patch"
    pf.write_text(patch, encoding="utf-8", newline="\n")
    try:
        for ctx in ([], ["-C2"], ["-C1"]):
            r = subprocess.run([GIT, "apply", "-R", "--whitespace=nowarn", *ctx, "_fix.patch"],
                               cwd=lib, capture_output=True, text=True)
            if r.returncode == 0:
                return "exact" if not ctx else ctx[0]
        return None
    finally:
        pf.unlink(missing_ok=True)


def functions_touched(original: str, reverted: str) -> list[str]:
    """Qualified names of the functions in `original` whose lines the revert changed."""
    lines = set()
    sm = difflib.SequenceMatcher(None, original.splitlines(), reverted.splitlines(), autojunk=False)
    for tag, i1, i2, _, _ in sm.get_opcodes():
        if tag != "equal":
            lines.update(range(i1 + 1, max(i2, i1 + 1) + 1))
    spans = []

    def walk(node, prefix):
        for ch in ast.iter_child_nodes(node):
            if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                name = f"{prefix}{ch.name}"
                if not isinstance(ch, ast.ClassDef):
                    spans.append((ch.lineno, ch.end_lineno, name))
                walk(ch, name + ".")
            else:
                walk(ch, prefix)

    walk(ast.parse(original), "")
    hit = set()
    for ln in lines:
        inner = [s for s in spans if s[0] <= ln <= s[1]]
        hit.add(min(inner, key=lambda s: s[1] - s[0])[2] if inner else "<module>")
    return sorted(hit)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, type=Path)
    ap.add_argument("--id", default=f"humanize-{inject.VERSION}-hist")
    ap.add_argument("--python", default=sys.executable)
    args = ap.parse_args()
    repo, bench_id = args.repo, args.id
    if git(repo, "rev-parse", f"{TAG}^{{commit}}").strip() != "a95004512dde4e8f0269946bb4af754382347441":
        raise SystemExit("repo tag 4.17.0 does not match the vendored commit")

    build_dir = inject.ROOT / "benchmark" / "build" / bench_id
    sealed_dir = inject.ROOT / "benchmark" / "sealed" / bench_id
    for d in (build_dir, sealed_dir):
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)
    (sealed_dir / "single").mkdir()

    scratch = Path(tempfile.mkdtemp(prefix="hist_"))
    lib = scratch / "lib"
    cands = candidate_commits(repo)
    print(f"[hist] {len(cands)} fix commits touch source + tests", flush=True)

    log, kept = [], []
    for c in cands:
        entry = {"sha": c["sha"][:10], "date": c["date"], "subject": c["subject"]}
        patch = src_patch(repo, c)
        n = changed_lines(patch)
        if n > MAX_CHANGED_LINES:
            log.append({**entry, "result": "rejected_too_large", "changed_lines": n})
            continue
        inject.fresh_copy(lib)
        mode = reverse_apply(lib, patch)
        if mode is None:
            log.append({**entry, "result": "rejected_does_not_apply_to_4.17.0"})
            continue
        files = {}
        for f in c["src"]:
            rel = "src/humanize/" + SRC_RE.match(f).group(1) + ".py"
            o = (inject.VENDOR / rel).read_text(encoding="utf-8")
            r = (lib / rel).read_text(encoding="utf-8")
            if o != r:
                files[rel] = (o, r)
        if not files:
            log.append({**entry, "result": "rejected_no_effective_change"})
            continue
        try:
            for rel, (_, r) in files.items():
                compile(r, rel, "exec")
        except SyntaxError:
            log.append({**entry, "result": "rejected_syntax_error"})
            continue
        run = inject.run_suite(lib, args.python)
        hidden = [t for t in run.failed if t.startswith("tests/")]
        oracle = [t for t in hidden if t.split("::")[0] in c["tests"]]
        if run.timed_out:
            result = "rejected_timeout"
        elif run.errors or run.exit_code not in (0, 1):
            result = "rejected_collection_or_import_error"
        elif not hidden:
            result = "rejected_no_hidden_test_fails"
        elif not oracle:
            result = "rejected_fix_tests_do_not_fail"
        else:
            result = "kept"
        funcs = sorted({f"{rel}::{fn}" for rel, (o, r) in files.items() for fn in functions_touched(o, r)})
        log.append({**entry, "result": result, "apply": mode, "changed_lines": n,
                    "tests_failed": len(run.failed), "oracle_tests": len(oracle)})
        print(f"[hist] {c['date']} {c['sha'][:8]} {result:38s} {c['subject'][:60]}", flush=True)
        if result == "kept":
            kept.append({"c": c, "files": files, "funcs": funcs, "hidden": hidden, "oracle": oracle,
                         "doc": [t for t in run.failed if t.startswith("src/")], "mode": mode, "n": n})

    # Combine newest first, one bug per function, no module-level changes shared.
    chosen, used = [], set()
    for k in sorted(kept, key=lambda k: k["c"]["date"], reverse=True):
        if used & set(k["funcs"]):
            next(e for e in log if e["sha"] == k["c"]["sha"][:10])["result"] = "kept_but_overlaps_newer_bug"
            continue
        used |= set(k["funcs"])
        chosen.append(k)

    # Build the combined variant by applying each chosen revert to the same tree.
    inject.fresh_copy(lib)
    bugs = []
    for i, k in enumerate(sorted(chosen, key=lambda k: k["c"]["date"]), 1):
        bug_id = f"HIST-{i:03d}"
        patch = src_patch(repo, k["c"])
        if reverse_apply(lib, patch) is None:
            raise SystemExit(f"{bug_id} no longer applies on top of the others; resolve by hand")
        single = "".join("".join(difflib.unified_diff(o.splitlines(True), r.splitlines(True),
                                                      fromfile=f"a/{rel}", tofile=f"b/{rel}"))
                         for rel, (o, r) in k["files"].items())
        (sealed_dir / "single" / f"{bug_id}.patch").write_text(single, encoding="utf-8", newline="\n")
        bugs.append({
            "bug_id": bug_id, "source": "historical",
            "upstream_commit": k["c"]["sha"], "fix_date": k["c"]["date"], "fix_subject": k["c"]["subject"],
            "files": sorted(k["files"]), "functions": k["funcs"], "changed_lines": k["n"],
            "apply_mode": k["mode"], "oracle_tests": k["oracle"], "killed_by": k["hidden"],
            "doctest_also_fails": bool(k["doc"]),
        })
    combo = inject.run_suite(lib, args.python)
    if combo.errors or combo.timed_out:
        raise SystemExit("combined historical variant does not import/run cleanly")

    work = build_dir / "work"
    shutil.copytree(lib / "src", work / "src", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    shutil.copytree(lib / "docs", work / "docs")
    for f in ("README.md", "LICENCE"):
        shutil.copy2(lib / f, work / f)
    (work / "tests").mkdir()
    (work / "tests" / "README.md").write_text(
        "Write your proof tests here. Each test must fail on this code and pass on correct code.\n",
        encoding="utf-8")

    manifest = {"benchmark_id": bench_id, "library": inject.LIBRARY, "version": inject.VERSION,
                "generator": "benchmark/historical.py", "upstream_tag": TAG,
                "candidates_total": len(cands), "bugs": bugs,
                "combined_variant_failing_tests": len(combo.failed)}
    (sealed_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8", newline="\n")
    (sealed_dir / "candidate_log.json").write_text(json.dumps(log, indent=1), encoding="utf-8", newline="\n")
    shutil.rmtree(scratch, ignore_errors=True)

    summary = {
        "benchmark_id": bench_id, "bugs": len(bugs),
        "by_file": {m: sum(1 for b in bugs if any(f.endswith(m) for f in b["files"]))
                    for m in inject.TARGET_MODULES},
        "fix_years": sorted({b["fix_date"][:4] for b in bugs}),
        "rejections": {r: sum(1 for e in log if e["result"] == r) for r in sorted({e["result"] for e in log})},
        "manifest_sha256": hashlib.sha256((sealed_dir / "manifest.json").read_bytes()).hexdigest(),
    }
    (build_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8", newline="\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
