# Proof-Backed Bug Hunt — a Multi-Agent Experiment

**Project 3 (Option 2: multi-agent pipeline).**

AI code reviewers are noisy: they report many "bugs" that are not real, so people stop trusting them.
This project builds a multi-agent bug-hunting system in which **no bug counts unless it is proven by an executable test**:
a test that **fails on the buggy code** and **passes on the original code**, checked by a script, not judged by an AI.

## How it is tested
- **Target:** small, real, well-tested open-source Python libraries.
- **Planted bugs from three sources:**
  1. Real historical bugs (real bug fixes, reverted)
  2. Bugs injected by a deterministic mutation script (no AI involved, fixed random seed)
  3. Clean control code with no bugs (to measure false alarms)
- **Hidden answer key:** a manifest the agents never see; a grading script scores their findings.
- **Metrics:** recall, precision, tokens and wall-clock time, compared against a single-agent baseline.

## Project record
- [`PROMPT_LOG.md`](PROMPT_LOG.md): every prompt from the student and a summary of Claude's response.
- A GitHub Pages site (coming) will show the design, agents, runs, findings, validation evidence, timeline and token usage.

## Status
Design phase. Specs come next.
