"""End-to-end check of the grader on the real sealed benchmarks, with no agents.

For every planted bug, build a "perfect proof": a proof file that re-uses the library's own
hidden test that catches that bug (the first oracle / killed_by test that PASSES on the
original; a bug with no such test is a benchmark defect and fails the check). A correct grader must
then score recall 1.0 with precision 1.0, and the same proofs must all be INVALID_PROOF
(they pass) on the clean control. Only metrics are printed; nothing from the answer key.

    python harness/selfcheck_oracle.py               # every sealed benchmark
    python harness/selfcheck_oracle.py humanize-dev

Evidence goes to runs/_checks/oracle-<benchmark>-<timestamp>/ (report.json, grade.json).
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import grade  # noqa: E402

TESTS = (grade.ROOT / "benchmark" / "vendor" / "humanize-4.17.0" / "tests").resolve()


def proof_source(nodeid: str) -> str:
    """'tests/test_x.py::test_y[param]' or '...::TestC::test_y' -> a proof importing that test."""
    path, *names = nodeid.split("::")
    module, top = Path(path).stem, names[0].split("[")[0]
    return (f"import sys\nsys.path.insert(0, {str(TESTS)!r})\n"
            f"from {module} import {top}  # noqa: F401  (re-collected here as the proof)\n")


def passing_on_original() -> set[str]:
    """Node ids of the hidden tests that PASS on the original (not skipped). humanize skips
    ~146 translation tests when .mo files aren't compiled; those can't serve as proofs."""
    import subprocess
    env = {k: v for k, v in os.environ.items() if not k.startswith(("PYTEST", "PYTHON"))}
    env.update(PYTHONPATH=str(TESTS.parent / "src"), PYTHONDONTWRITEBYTECODE="1")
    out = subprocess.run([grade.DEFAULT_PYTHON, "-m", "pytest", "-v", "--tb=no", "-p", "no:cacheprovider",
                          "--ignore=tests/test_benchmarks.py", "-o", "console_output_style=classic",
                          "tests"], cwd=TESTS.parent, env=env, capture_output=True, text=True,
                         encoding="utf-8", errors="replace").stdout
    return {line.rsplit(" PASSED", 1)[0].strip() for line in out.splitlines() if line.rstrip().endswith("PASSED")}


def check(bench_id: str, passing: set[str]) -> dict:
    bench = grade.load_benchmark(bench_id)
    run = grade.ROOT / "runs" / "_checks" / f"oracle-{bench_id}-{time.strftime('%Y%m%d-%H%M%S')}"
    (run / "proofs").mkdir(parents=True)
    findings, no_clean_oracle = [], []
    for b in bench.bugs:
        tests = b.get("oracle_tests") or b["killed_by"]
        clean = [t for t in tests if t in passing]
        if not clean:
            no_clean_oracle.append(b["bug_id"])
        nodeid = (clean or tests)[0]
        fid = f"ORACLE-{b['bug_id']}"
        (run / "proofs" / f"{fid}.py").write_text(proof_source(nodeid), encoding="utf-8")
        file, fn = sorted(grade.bug_locations(b))[0]
        findings.append({"id": fid, "state": "proven", "file": f"src/humanize/{file}",
                         "function": fn, "line": b.get("line"), "test_file": f"proofs/{fid}.py",
                         "skeptic": "approve"})
    report = {"benchmark_id": bench_id, "findings": findings,
              "note": "grader self-check: proofs are the library's own hidden tests"}
    (run / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    res = grade.grade(report, run, bench)
    (run / "grade.json").write_text(json.dumps(res, indent=2), encoding="utf-8")

    control = grade.grade(report, run, grade.load_benchmark("humanize-4.17.0-control"))
    m = res["metrics"]
    verdicts = sorted({g["verdict"] for g in res["findings"]})
    ok = (not no_clean_oracle and m["recall"] == 1.0 and m["precision"] == 1.0
          and all(g["verdict"] == "INVALID_PROOF" for g in control["findings"]))
    out = {"benchmark": bench_id, "ok": ok, "recall": m["recall"], "bugs_without_passing_oracle": len(no_clean_oracle), "precision": m["precision"],
           "verdicts": verdicts, "control_verdicts": sorted({g["verdict"] for g in control["findings"]}),
           "grader_seconds": res["grader_seconds"], "evidence": run.relative_to(grade.ROOT).as_posix()}
    (run / "selfcheck.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    return out


if __name__ == "__main__":
    ids = sys.argv[1:] or sorted(p.name for p in (grade.ROOT / "benchmark" / "sealed").iterdir() if p.is_dir())
    passing = passing_on_original()
    results = [check(i, passing) for i in ids]
    print(json.dumps(results, indent=2))
    sys.exit(0 if all(r["ok"] for r in results) else 1)
