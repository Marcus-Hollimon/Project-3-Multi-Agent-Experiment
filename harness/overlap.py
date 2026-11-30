"""How much did the parallel hunters duplicate each other? (summative evaluation, D-037)

For every official team run (any multi-* system) this reads the hunters' raw candidates and the triager's merges,
and scores each candidate against the revealed answer key with the grader's own location rule
(grade.bug_locations: file + function). No AI judgment; writes results/overlap.json.

Per run:
  hunters, candidates            hunters that reported anything, and their raw candidates
  duplicate_share                share of candidates the triager merged into another hunter's candidate
  bugs_located                   planted bugs whose location at least one hunter named
  hunters_per_located_bug        mean number of distinct hunters naming each located bug
  bugs_named_by_one_hunter       located bugs only one hunter named (the unique contributions)

    python harness/overlap.py
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

import compare
import grade

ROOT = Path(__file__).resolve().parent.parent
DEV = "humanize-dev"


def j(p: Path):
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def run_overlap(run: Path, bugs: list[dict]) -> dict | None:
    cands = (j(run / "candidates.json") or {}).get("candidates")
    tri = j(run / "triaged.json")
    if not cands or tri is None:
        return None
    hunters = sorted({c["hunter"] for c in cands})
    merged = sum(max(len(t.get("merged_from") or []) - 1, 0) for t in tri.get("candidates", []))
    named: dict[str, set[str]] = defaultdict(set)
    for c in cands:
        loc = (Path(c.get("file", "")).name, str(c.get("function", "")).split(".")[-1])
        for b in bugs:
            if loc in grade.bug_locations(b):
                named[b["bug_id"]].add(c["hunter"])
    per_bug = [len(h) for h in named.values()]
    return {"run": run.name, "hunters": len(hunters), "candidates": len(cands), "triaged": len(tri.get("candidates", [])),
            "duplicate_share": round(merged / len(cands), 4), "bugs_planted": len(bugs), "bugs_located": len(named),
            "hunters_per_located_bug": round(mean(per_bug), 3) if per_bug else None,
            "bugs_named_by_one_hunter": sum(1 for n in per_bug if n == 1),
            "named_by": {b: sorted(h) for b, h in sorted(named.items())}}


def main() -> int:
    out = {"rule": "candidate names a planted bug's file + function (grade.bug_locations)", "benchmarks": {}}
    for bench_dir in sorted((ROOT / "benchmark" / "sealed").iterdir()):
        bench = bench_dir.name
        if bench == DEV:
            continue
        bugs = j(bench_dir / "manifest.json")["bugs"]
        systems = {}
        for system, s in compare.summarize(bench).items():
            if not system.startswith("multi-"):
                continue
            rows = [r for r in (run_overlap(ROOT / "runs" / rid, bugs) for rid in s["runs"]) if r]
            if not rows:
                continue
            keys = ("hunters", "candidates", "triaged", "duplicate_share", "bugs_located",
                    "hunters_per_located_bug", "bugs_named_by_one_hunter")
            systems[system] = {"runs": rows, "mean": {k: round(mean(r[k] for r in rows if r[k] is not None), 3) for k in keys}}
        out["benchmarks"][bench] = systems
    path = ROOT / "results" / "overlap.json"
    path.write_text(json.dumps(out, indent=1), encoding="utf-8")
    for bench, systems in out["benchmarks"].items():
        print(bench)
        for system, s in systems.items():
            print(f"  {system:22s} {s['mean']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
