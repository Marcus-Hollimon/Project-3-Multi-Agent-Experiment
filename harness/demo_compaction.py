"""Live check that an agent survives auto-compaction using its NOTES.md state file.

The agent reads 6 long files, one at a time. Each hides one code word in the middle. The
compaction window is set to the CLI minimum (100k) so compaction must happen partway through.
Pass = at least one compaction was logged AND the final answer lists all 6 code words, which
it can only do if the words recorded in NOTES.md before compaction came back afterwards.

Run:  .venv\\Scripts\\python.exe harness/demo_compaction.py   (costs a few cents on haiku)
Evidence is written to runs/_checks/compaction-<timestamp>/.
"""

from __future__ import annotations

import json
import random
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from harness.agent_runner import ROOT, run_agent  # noqa: E402

WORDS = ["BRAMBLE", "QUASAR", "TOFFEE", "ZEPHYR", "MOLLUSK", "PIVOT"]


def make_files(workdir: Path, rng: random.Random) -> None:
    vocab = ["alpha", "river", "stone", "lamp", "cloud", "orbit", "cedar", "ink", "marble", "fern"]
    for i, word in enumerate(WORDS, 1):
        lines = [" ".join(rng.choice(vocab) for _ in range(10)) for _ in range(1100)]
        lines[550] = f"The code word for file {i} is {word}."
        (workdir / f"part{i}.txt").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    stamp = time.strftime("%Y%m%d-%H%M%S")
    agent_dir = ROOT / "runs" / "_checks" / f"compaction-{stamp}"
    workdir = Path(tempfile.mkdtemp(prefix="bughunt_compact_"))
    make_files(workdir, random.Random(42))
    prompt = (
        "There are six files, part1.txt to part6.txt, in your working directory. Process them in "
        "order, one per step: read the WHOLE file with the Read tool (no Grep, no Bash), find the "
        "sentence 'The code word for file N is ...', and record the word in NOTES.md before moving "
        "on. When all six are done, answer with one line: the six code words in order, separated by "
        "commas, and nothing else."
    )
    r = run_agent(role="compaction-check", prompt=prompt, workdir=workdir, agent_dir=agent_dir,
                  model="haiku", effort="low", compact_at=100_000,
                  tools=["Read", "Write", "Edit"], max_budget_usd=1.0, timeout_s=1200)
    answer = r["result"].strip()
    got = [w.strip().upper() for w in answer.replace("\n", ",").split(",") if w.strip()]
    compactions = [c for c in r["compactions"] if c.get("trigger")]
    reinjected = [c for c in r["compactions"] if c.get("event") == "notes_reinjected"]
    verdict = {
        "compactions_logged": len(compactions),
        "notes_reinjected": len(reinjected),
        "answer": answer,
        "all_words_correct": got == WORDS,
        "passed": bool(compactions) and bool(reinjected) and got == WORDS,
        "cost_usd": r["usage"]["cost_usd"],
        "turns": r["usage"]["num_turns"],
    }
    (agent_dir / "verdict.json").write_text(json.dumps(verdict, indent=2), encoding="utf-8")
    print(json.dumps(verdict, indent=2))


if __name__ == "__main__":
    main()
