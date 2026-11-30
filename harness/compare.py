"""Tabulate results per system on one benchmark: mean and range over its runs. No AI.

    python harness/compare.py --benchmark humanize-4.17.0-t1-s20261129            # markdown table
    python harness/compare.py --benchmark humanize-4.17.0-t1-s20261129 --json out.json

Only complete, untruncated runs that have been graded are counted; every run id is listed.
Proof metrics come from grade.json; claim metrics (location match, D-034) from claims_grade.json.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent.parent
METRICS = [  # (key, label, source)
    ("recall", "Recall (proven)", "grade"),
    ("precision", "Precision (official)", "grade"),
    ("precision_excl_preexisting", "Precision excl. pre-existing", "grade"),
    ("proven", "Proven findings", "grade"),
    ("true_positive_findings", "True-positive findings", "grade"),
    ("false_positive", "False positives", "grade"),
    ("invalid_proof", "Invalid proofs", "grade"),
    ("possible_preexisting", "Possible pre-existing", "grade"),
    ("unproven", "Unproven", "grade"),
    ("control_alarms", "Control alarms (proven on clean code)", "grade"),
    ("claims", "Claims", "claims"),
    ("false_alarms", "Claims not at a planted bug", "claims"),
    ("location_recall", "Recall (claims, by location)", "claims"),
    ("cost_usd", "Cost (USD)", "usage"),
    ("agents", "Agent calls", "usage"),
    ("wall_min", "Wall time (min)", "usage"),
]


def load(d: Path) -> dict | None:
    def j(name):
        p = d / name
        return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None
    cfg, st, g, u = j("config.json"), j("status.json"), j("grade.json"), j("usage_summary.json")
    if not (cfg and st and g and u) or st.get("status") != "complete" or st.get("truncated"):
        return None
    cg = j("claims_grade.json") or {}
    row = {"run_id": d.name, "system": cfg["system"], "benchmark": cfg["benchmark"]}
    for key, _, src in METRICS:
        if src == "grade":
            row[key] = g["metrics"].get(key)
        elif src == "claims":
            row[key] = cg.get(key)
        elif key == "wall_min":
            row[key] = round(st["wall_seconds"] / 60, 1)
        else:
            row[key] = u["total"].get(key)
    if cfg.get("no_prover"):   # proof metrics are meaningless without proofs
        for k in ("recall", "precision", "precision_excl_preexisting"):
            row[k] = None
    return row


def summarize(benchmark: str, runs_dir: Path | None = None) -> dict:
    by = defaultdict(list)
    for d in sorted((runs_dir or ROOT / "runs").iterdir()):
        r = load(d) if d.is_dir() else None
        if r and r["benchmark"] == benchmark:
            by[r["system"]].append(r)
    out = {}
    for system, rows in by.items():
        s = {"runs": [r["run_id"] for r in rows], "n": len(rows)}
        for key, _, _ in METRICS:
            vals = [r[key] for r in rows if r[key] is not None]
            s[key] = ({"mean": round(mean(vals), 4), "min": min(vals), "max": max(vals), "values": vals}
                      if vals else None)
        out[system] = s
    return out


def markdown(summary: dict) -> str:
    systems = sorted(summary)
    lines = ["| Metric | " + " | ".join(f"{s} (n={summary[s]['n']})" for s in systems) + " |",
             "|---|" + "---|" * len(systems)]
    for key, label, _ in METRICS:
        cells = []
        for s in systems:
            v = summary[s][key]
            cells.append("—" if v is None else
                         f"{v['mean']:.3g}" + (f" ({v['min']:.3g}–{v['max']:.3g})" if v["min"] != v["max"] else ""))
        lines.append(f"| {label} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--benchmark", required=True)
    ap.add_argument("--json", type=Path)
    a = ap.parse_args()
    s = summarize(a.benchmark)
    if a.json:
        a.json.write_text(json.dumps({"benchmark": a.benchmark, "systems": s}, indent=2), encoding="utf-8")
    print(markdown(s))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
