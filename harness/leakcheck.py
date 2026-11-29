"""Leak check (spec 03): an agent workspace must contain nothing from the hidden side.

    python harness/leakcheck.py <workspace>     # exit 1 and list violations if anything leaked

Hidden side = every file under benchmark/sealed/ (answer keys, single-bug patches, logs) and the
library's own test suite (benchmark/vendor/*/tests/). A workspace file "leaks" if its bytes equal
any hidden file (renaming doesn't help), or if it is named manifest.json or candidate_log.json.
Empty files are skipped (an empty __init__.py would match everywhere).
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HIDDEN_NAMES = {"manifest.json", "candidate_log.json"}


def default_hidden_roots() -> list[Path]:
    return [ROOT / "benchmark" / "sealed", *sorted((ROOT / "benchmark" / "vendor").glob("*/tests"))]


def _digests(roots: list[Path]) -> dict[str, str]:
    out = {}
    for r in roots:
        if r.is_dir():
            for p in r.rglob("*"):
                if p.is_file() and p.stat().st_size:
                    out.setdefault(hashlib.sha256(p.read_bytes()).hexdigest(), str(p.relative_to(r.parent)))
    return out


def check_workspace(workspace: Path, hidden_roots: list[Path] | None = None) -> list[str]:
    hidden = _digests(hidden_roots if hidden_roots is not None else default_hidden_roots())
    problems = []
    for p in sorted(workspace.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(workspace).as_posix()
        if p.name in HIDDEN_NAMES:
            problems.append(f"{rel}: forbidden file name")
        elif p.stat().st_size and (h := hashlib.sha256(p.read_bytes()).hexdigest()) in hidden:
            problems.append(f"{rel}: same bytes as hidden file {hidden[h]}")
    return problems


if __name__ == "__main__":
    probs = check_workspace(Path(sys.argv[1]))
    print("\n".join(probs) if probs else "no leaks")
    sys.exit(1 if probs else 0)
