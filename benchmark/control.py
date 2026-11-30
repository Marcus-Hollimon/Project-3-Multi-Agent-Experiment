"""Build the clean-control workspace (spec 02, Source 3: clean controls; D-039).

benchmark/build/humanize-4.17.0-control/work is the UNMODIFIED vendored humanize 4.17.0, laid out exactly like
the buggy workspaces that inject.py writes (source + docs + README + LICENCE, no tests, the same tests/README.md),
so the agents cannot tell a control from a benchmark. There is nothing to hide, so there is no sealed answer key:
the grader treats any "-control" benchmark as "every proven finding is a CONTROL_ALARM" (harness/grade.py).

    python benchmark/control.py
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inject  # noqa: E402
import seal  # noqa: E402

BENCH_ID = "humanize-4.17.0-control"


def build(out_root: Path = inject.ROOT / "benchmark" / "build") -> Path:
    build_dir = out_root / BENCH_ID
    if build_dir.exists():
        raise SystemExit(f"{build_dir} already exists; builds are never overwritten")
    lib, work = inject.VENDOR, build_dir / "work"
    # Same layout as inject.build() writes for a buggy variant (D-012: no tests visible).
    shutil.copytree(lib / "src", work / "src", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    shutil.copytree(lib / "docs", work / "docs")
    for f in ("README.md", "LICENCE"):
        shutil.copy2(lib / f, work / f)
    (work / "tests").mkdir()
    (work / "tests" / "README.md").write_text(
        "Write your proof tests here. Each test must fail on this code and pass on correct code.\n",
        encoding="utf-8")
    summary = {"benchmark_id": BENCH_ID, "control": True, "bugs": 0, "by_file": {},
               "source": "benchmark/vendor/humanize-4.17.0, unmodified",
               "work_tree_sha256": seal.tree_hash(work),
               "vendor_src_tree_sha256": seal.tree_hash(lib / "src")}
    (build_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8", newline="\n")
    return build_dir


if __name__ == "__main__":
    d = build()
    print(f"built {d.relative_to(inject.ROOT)}")
