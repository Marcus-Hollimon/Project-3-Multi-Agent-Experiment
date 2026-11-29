"""Check how planted bug types spread across seeds (D-019).

Builds the benchmark for several seeds in parallel, then reports, per operator, the bug count
for each seed and the mean. An operator is flagged "consistently low" when it gets fewer than
LOW_FLOOR bugs in most seeds; the fix is then to widen that operator so it has more sites.

Run:  .venv\\Scripts\\python.exe benchmark/operator_spread.py --seeds 1 2 3 4 5
Writes benchmark/spread.json (counts only, no bug locations, so it is safe to commit).
Spread builds are deleted afterwards; they are not benchmarks.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "benchmark"))
from inject import OPERATORS  # noqa: E402

LOW_FLOOR = 2


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3, 4, 5])
    ap.add_argument("--count", type=int, default=20)
    args = ap.parse_args()

    procs = {}
    for s in args.seeds:
        bid = f"spread-s{s}"
        procs[s] = (bid, subprocess.Popen(
            [sys.executable, str(ROOT / "benchmark" / "inject.py"), "--seed", str(s),
             "--count", str(args.count), "--id", bid],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
    per_seed = {}
    for s, (bid, p) in procs.items():
        p.wait()
        summ = ROOT / "benchmark" / "build" / bid / "summary.json"
        per_seed[s] = json.loads(summ.read_text(encoding="utf-8")) if summ.exists() else None
        for d in ("build", "sealed"):
            shutil.rmtree(ROOT / "benchmark" / d / bid, ignore_errors=True)

    ok = {s: v for s, v in per_seed.items() if v}
    table = {}
    for op in OPERATORS:
        counts = [ok[s]["by_operator"][op] for s in ok]
        low = sum(1 for c in counts if c < LOW_FLOOR)
        table[op] = {"per_seed": counts, "mean": round(sum(counts) / max(len(counts), 1), 2),
                     "consistently_low": low > len(counts) / 2}
    report = {"seeds": list(ok), "failed_seeds": [s for s in per_seed if not per_seed[s]],
              "bugs_per_seed": [ok[s]["bugs"] for s in ok], "low_floor": LOW_FLOOR,
              "by_operator": table}
    (ROOT / "benchmark" / "spread.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
