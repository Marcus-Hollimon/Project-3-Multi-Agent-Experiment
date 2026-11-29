# 00 — Overview: Problem, Approach, Success Criteria

## The problem
AI code reviewers flag many "bugs" that are not real. Developers learn to ignore them, so the real bugs get ignored too.
The underlying issue is **trust**: an AI's claim that "this is a bug" is an opinion, and a skeptical developer has no cheap way to check it.

**Our answer:** a bug hunter that is not allowed to *claim* a bug, only to *prove* one.
A bug report counts only if it comes with an executable test that **fails on the current code**.
In our experiment, we also check that the test **passes on the known-correct original**. That second check is done by a script, not by an AI.

## Why multi-agent instead of a single agent
Each reason maps to a lecture concept and is **tested**, not just asserted (see `04-experiment.md`, baseline and ablations).

| Reason | Lecture concept | How we test it |
|---|---|---|
| **Parallel, independent work.** Each module and each bug class can be examined separately, and each candidate bug can be proven separately. | Concurrent / fan-out | Wall-clock time and recall, compared with a single agent |
| **Context isolation.** A prover writing a test for one bug should not have 40 other suspicions in its context. A hunter reading one module should not hold the whole library. | Context protection | Recall and precision as the codebase size grows |
| **Specialization.** "Find suspicious code" (broad, creative) and "write a strict test that fails" (narrow, rigid) need different prompts and tools. | Specialization: prompts and tools | Ablation: one generalist hunter vs specialist hunters |
| **Maker-checker.** The agent that suspects a bug should not be the one that decides it is real. A separate skeptic agent and a script judge. | Maker-checker loop | Ablation: with vs without the prover and skeptic stage |

**What we expect multi-agent to cost:** the lecture cites 3–10x more tokens. We measure it. The project's claim is only that the extra tokens buy **measurably more proven bugs and fewer false alarms**. If they don't, that is a reportable result.

## Success criteria
A run is "good" when, on the benchmark (`02-benchmark.md`):
- **Precision ≥ 0.9**: at least 90% of reported (proven) bugs are real, verified against the original.
- **Recall**: as high as possible. Target ≥ 0.6 on injected bugs, reported separately for historical bugs.
- **Clean controls**: at most 1 false alarm per clean run.
- **Beats the single-agent baseline** on proven bugs found within a comparable token budget, *or* we explain honestly why not.
- **Every number on the site can be reproduced** from committed data and scripts.

## Project phases (details in `STATUS.md`)
1. Specs (this folder)
2. Benchmark: choose the libraries, inject bugs, seal the answer key
3. Harness: runner, grader, token logging, plus tests of the harness itself
4. Agents v1, then the first full run and evaluation
5. Refine and iterate (v2, v3, ...), each with a recorded weakness, change and measured effect
6. Single-agent baseline and ablations
7. Site (GitHub Pages), built up throughout and finished at the end
8. Summative evaluation: critiques and responses

## Spec index
- `00-overview.md`: this file
- `01-agents.md`: agents, roles, inputs and outputs, how they are specified
- `02-benchmark.md`: targets, planted bugs, answer key, sealing
- `03-grading.md`: what counts as proof, matching findings to bugs, metrics
- `04-experiment.md`: runs, baseline, ablations, iterations, token tracking
- `05-site.md`: the GitHub Pages site
- `DECISIONS.md`: decision log (who decided, and why)
- `STATUS.md`: current phase and next steps (the compaction anchor)
