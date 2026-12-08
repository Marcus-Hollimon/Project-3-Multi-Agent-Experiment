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
  generalist_in_team             a specialist team run that also had a generalist hunter (D-041)
  specialists_only               for those runs: the same measures with the generalist's candidates left out
                                 (D-043). Hunters run in parallel and never see each other's output, so this is
                                 what the specialists alone produced; the triager's merge groups are reused.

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


def _measure(cands: list[dict], tri: list[dict], bugs: list[dict], keep=lambda h: True) -> dict:
    hunter_of = {c.get("id"): c["hunter"] for c in cands}
    cs = [c for c in cands if keep(c["hunter"])]
    merged = sum(max(len([m for m in (t.get("merged_from") or []) if m not in hunter_of or keep(hunter_of[m])]) - 1, 0)
                 for t in tri)
    named: dict[str, set[str]] = defaultdict(set)
    for c in cs:
        loc = (Path(c.get("file", "")).name, str(c.get("function", "")).split(".")[-1])
        for b in bugs:
            if loc in grade.bug_locations(b):
                named[b["bug_id"]].add(c["hunter"])
    per_bug = [len(h) for h in named.values()]
    return {"hunters": len({c["hunter"] for c in cs}), "candidates": len(cs),
            "duplicate_share": round(merged / len(cs), 4) if cs else None, "bugs_located": len(named),
            "hunters_per_located_bug": round(mean(per_bug), 3) if per_bug else None,
            "bugs_named_by_one_hunter": sum(1 for n in per_bug if n == 1),
            "named_by": {b: sorted(h) for b, h in sorted(named.items())}}


def run_overlap(run: Path, bugs: list[dict]) -> dict | None:
    cands = (j(run / "candidates.json") or {}).get("candidates")
    tri = j(run / "triaged.json")
    if not cands or tri is None:
        return None
    tri_c = tri.get("candidates", [])
    m = _measure(cands, tri_c, bugs)
    hunters = {c["hunter"] for c in cands}
    is_gen = lambda h: "generalist" in h  # noqa: E731
    mixed = any(is_gen(h) for h in hunters) and not all(is_gen(h) for h in hunters)
    out = {"run": run.name, "hunters": m["hunters"], "candidates": m["candidates"], "triaged": len(tri_c),
           "duplicate_share": m["duplicate_share"], "bugs_planted": len(bugs), "bugs_located": m["bugs_located"],
           "hunters_per_located_bug": m["hunters_per_located_bug"],
           "bugs_named_by_one_hunter": m["bugs_named_by_one_hunter"], "named_by": m["named_by"],
           "generalist_in_team": mixed}
    if mixed:
        sp = _measure(cands, tri_c, bugs, keep=lambda h: not is_gen(h))
        del sp["named_by"]
        out["specialists_only"] = sp
    return out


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
            if any(r["generalist_in_team"] for r in rows):
                # D-043: every run's specialists alone (a run without the stray generalist counts as it is)
                sp = [r.get("specialists_only") or r for r in rows]
                skeys = ("candidates", "duplicate_share", "bugs_located", "hunters_per_located_bug")
                systems[system]["specialists_only_mean"] = {k: round(mean(x[k] for x in sp if x[k] is not None), 3) for k in skeys}
                systems[system]["runs_with_generalist"] = sum(r["generalist_in_team"] for r in rows)
        out["benchmarks"][bench] = systems
    path = ROOT / "results" / "overlap.json"
    path.write_text(json.dumps(out, indent=1), encoding="utf-8")
    for bench, systems in out["benchmarks"].items():
        print(bench)
        for system, s in systems.items():
            print(f"  {system:22s} {s['mean']}")
            if "specialists_only_mean" in s:
                print(f"  {'  specialists only':22s} {s['specialists_only_mean']}  ({s['runs_with_generalist']} runs had a generalist)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
