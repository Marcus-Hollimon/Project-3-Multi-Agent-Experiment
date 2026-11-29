"""Claims grader: scores a run's bug CLAIMS by location only (D-034). No AI, no tests run.

    python harness/grade_claims.py --run-dir runs/<run_id>

This is how an ordinary AI reviewer (the `no-prover` ablation) is scored, since it produces no
proofs. A claim is a HIT if it names the file and function of a planted bug (the same location
rule the proof grader uses for attribution, grade.bug_locations); every other claim is a FALSE
ALARM. The rule is generous to the reviewer: a hit needs only the right function, not the right
reason. So the false-alarm count is a lower bound and claim precision an upper bound.

Claims scored: the triaged list (`triaged.json`) if the run has one, else every finding in
`report.json`. Output: <run_dir>/claims_grade.json (never overwritten).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import grade  # noqa: E402


def claims_of(run_dir: Path) -> tuple[str, list[dict]]:
    tri = run_dir / "triaged.json"
    if tri.is_file():
        return "triaged.json", json.loads(tri.read_text(encoding="utf-8"))["candidates"]
    return "report.json", json.loads((run_dir / "report.json").read_text(encoding="utf-8"))["findings"]


def score(claims: list[dict], bugs: list[dict]) -> dict:
    where = {b["bug_id"]: grade.bug_locations(b) for b in bugs}
    rows, hit_bugs = [], set()
    for c in claims:
        loc = (Path(c.get("file", "")).name, str(c.get("function", "")).split(".")[-1])
        ids = sorted(b for b, locs in where.items() if loc in locs)
        hit_bugs.update(ids)
        rows.append({"id": c.get("id"), "file": c.get("file"), "function": c.get("function"),
                     "result": "hit" if ids else "false_alarm"})
    hits = sum(r["result"] == "hit" for r in rows)
    return {
        "claims": len(rows),
        "hits": hits,
        "false_alarms": len(rows) - hits,
        "claim_precision": round(hits / len(rows), 4) if rows else None,
        "bugs_at_claimed_location": len(hit_bugs),
        "location_recall": round(len(hit_bugs) / len(bugs), 4) if bugs else None,
        "rows": rows,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-dir", required=True, type=Path)
    ap.add_argument("--benchmark")
    a = ap.parse_args()
    out = a.run_dir / "claims_grade.json"
    if out.exists():
        raise SystemExit(f"{out} already exists; runs are append-only")
    report = json.loads((a.run_dir / "report.json").read_text(encoding="utf-8"))
    bench = grade.load_benchmark(a.benchmark or report["benchmark_id"])
    source, claims = claims_of(a.run_dir)
    result = {"benchmark_id": bench.bench_id, "rule": "D-034 location match (file + function)",
              "source": source, **score(claims, bench.bugs)}
    out.write_text(json.dumps(result, indent=2), encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in result.items() if k != "rows"}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
