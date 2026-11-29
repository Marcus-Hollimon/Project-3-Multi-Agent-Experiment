"""Commit-reveal seal for the benchmark answer keys (spec 02, "Sealing").

    python benchmark/seal.py            # write benchmark/SEAL.txt for every folder in benchmark/sealed/
    python benchmark/seal.py --verify   # recompute and compare with benchmark/SEAL.txt (exit 1 on mismatch)

For each benchmark id it records:
  - manifest_sha256: sha256 of sealed/<id>/manifest.json (the answer key)
  - sealed_tree_sha256: hash of the whole sealed folder (answer key, single-bug patches, candidate log)
  - work_tree_sha256: hash of build/<id>/work (the exact code the agents are given)

A "tree hash" is the sha256 of a text listing, one line per file sorted by path:
    <sha256 of the file's bytes>  <path relative to the folder, with forward slashes>
It depends only on file names and bytes, so anyone can recompute it on any OS
(no archive timestamps or permissions involved). This script prints no answer-key content.

SEAL.txt is committed BEFORE any agent run. The sealed folders are committed only after the
final run (the reveal). Anyone can then run --verify and compare against the earlier commit.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEALED = ROOT / "benchmark" / "sealed"
BUILD = ROOT / "benchmark" / "build"
SEAL_FILE = ROOT / "benchmark" / "SEAL.txt"
IGNORE = {"__pycache__", ".pytest_cache"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def tree_listing(folder: Path) -> str:
    lines = []
    for p in sorted(folder.rglob("*"), key=lambda p: p.relative_to(folder).as_posix()):
        rel = p.relative_to(folder)
        if p.is_dir() or IGNORE & set(rel.parts) or p.suffix == ".pyc":
            continue
        lines.append(f"{sha256_bytes(p.read_bytes())}  {rel.as_posix()}\n")
    return "".join(lines)


def tree_hash(folder: Path) -> str:
    return sha256_bytes(tree_listing(folder).encode("utf-8"))


def compute() -> dict[str, dict[str, str]]:
    out = {}
    for d in sorted(p for p in SEALED.iterdir() if p.is_dir()):
        work = BUILD / d.name / "work"
        if not (d / "manifest.json").exists() or not work.is_dir():
            raise SystemExit(f"{d.name}: missing manifest.json or build/{d.name}/work")
        out[d.name] = {
            "manifest_sha256": sha256_bytes((d / "manifest.json").read_bytes()),
            "sealed_tree_sha256": tree_hash(d),
            "work_tree_sha256": tree_hash(work),
        }
    return out


def render(seals: dict[str, dict[str, str]]) -> str:
    head = [
        "# Benchmark seal (commit-reveal). Written by benchmark/seal.py. Do not edit by hand.",
        "# Committed before any agent run; the sealed folders are revealed after the final run.",
        "# Verify after the reveal:  python benchmark/seal.py --verify",
        "# Tree hash = sha256 of the lines '<sha256 of file bytes>  <relative/path>' sorted by path.",
        "",
    ]
    body = []
    for bid, h in seals.items():
        body.append(f"[{bid}]")
        body += [f"{k} = {v}" for k, v in h.items()]
        body.append("")
    return "\n".join(head + body)


def parse(text: str) -> dict[str, dict[str, str]]:
    out, cur = {}, None
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            cur = out.setdefault(line[1:-1], {})
        elif cur is not None and " = " in line:
            k, v = line.split(" = ", 1)
            cur[k] = v
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()
    now = compute()
    if not args.verify:
        SEAL_FILE.write_text(render(now), encoding="utf-8", newline="\n")
        print(f"wrote {SEAL_FILE.relative_to(ROOT)} for {len(now)} benchmark(s): {', '.join(now)}")
        return 0
    sealed = parse(SEAL_FILE.read_text(encoding="utf-8"))
    ok = True
    for bid, hashes in sealed.items():
        for k, v in hashes.items():
            got = now.get(bid, {}).get(k)
            status = "OK" if got == v else "MISMATCH"
            ok &= got == v
            print(f"{status:8s} {bid:32s} {k}")
    for bid in set(now) - set(sealed):
        print(f"UNSEALED {bid}")
    print("seal verified" if ok else "SEAL DOES NOT MATCH")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
