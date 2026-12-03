# 04 — Experiment Protocol: Runs, Baseline, Iterations, Tokens

## Run record (`runs/<run_id>/`)
Each run directory is append-only and contains:
- `config.json`: system version (e.g. `multi-v2`), prompt versions per agent, model per agent, benchmark id and seal hash, seed, budgets, timestamp, git commit of the code
- `agents/<agent_id>/`: inputs, raw output, `NOTES.md`, `usage.json`
- `findings.json`: pipeline output (proven / rejected / unproven)
- `grades.json`: grader output
- `metrics.json`: computed metrics
- `status`: `complete` or `invalid` plus a reason

`harness/build_site_data.py` turns `runs/` into the JSON files the site reads.

## Systems compared
| System | What it is | Purpose |
|---|---|---|
| `single` | **One agent** with the same tools (read, run Python, write and run tests), the full task, and a token budget equal to the multi-agent run's mean | The baseline that has to be beaten. Built in `harness/single.py` (D-032): same code pre-check of proofs, no skeptic |
| `multi-vN` | The full pipeline in `01-agents.md`, version N | The system under test |
| `multi-v3` | Iteration 2 (D-040): v2 prompts, one generalist hunter per shard, and a second independent prover for every candidate left unproven or rejected | Moves budget from finding (overlap) to proving (the bottleneck) |
| Ablation: `no-skeptic` | Multi-agent without the Skeptic stage | Does maker-checker add precision? |
| Ablation: `generalist` | One generalist hunter per shard instead of 4 specialists | Does specialization add recall? |
| Ablation: `no-prover` | Hunters' candidates reported directly (classic "AI reviewer"), after triage; scored by location, `harness/grade_claims.py` (D-034) | Shows the false-alarm problem we set out to fix |

`no-prover` is likely the first thing the site shows: "this is what an ordinary AI reviewer looks like," next to our system.

## Iteration loop (REFINE / ITERATE)
Each iteration is one entry in `specs/ITERATIONS.md`:
1. **Observed weakness**, with evidence: metric values and example finding ids.
2. **Hypothesis**: why it happens.
3. **Change**: exactly which prompt, schema or orchestration changed, with a diff link.
4. **Result**: metrics before → after (mean and range over at least 3 runs).
5. **Verdict**: kept or reverted.
Stop when the success criteria in `00-overview.md` are met, or when two iterations in a row show no meaningful gain. Record which happened.

Likely early weaknesses (predictions to check, not assumptions): duplicate candidates across hunters; tests asserting the code's current behavior "inverted" instead of the documented behavior; provers producing tests that error instead of failing; a skeptic that approves everything; hunters ignoring their bug class.

## Token tracking
- Every agent call writes `usage.json`: input, output, cache-read and cache-write tokens, cost if the runner reports it, wall-clock time, model, agent role.
- The orchestrator also logs its own overhead (normally zero tokens, since it is code).
- Per-run totals are broken down by **stage** (map, hunt, triage, prove, check, report).
- **Development-side tokens** (this Claude Code session building the project) are tracked separately with a script that reads the Claude Code transcript files. They are reported on the site's Tokens page, next to experiment tokens, with the effect of compactions marked. **Implemented (D-038):** `harness/dev_tokens.py` reads the main conversation's transcript and writes `results/dev_tokens.json` (numbers only); subagents and the harness's sign-in checks are excluded.

## Budgets (protect the student's usage limits)
- Each run has a hard token cap enforced by the orchestrator. Hitting it ends the run and marks it `status: complete, truncated: true`.
- **Model (D-015): every agent, and the single-agent baseline, runs `claude-sonnet-5-5` at `--effort medium`.** Same model and effort on both sides keeps the multi vs single comparison fair: any difference comes from the architecture, not the model. Changing a role's model later is an iteration with its own before/after numbers, recorded in `config.json` and `DECISIONS.md`.
- A **small development benchmark** (a fixture with about 3 bugs) is used for debugging prompts. The full benchmark is used only for recorded runs.
