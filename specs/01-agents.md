# 01 — Agents: Roles, Contracts, Specification Process

## Architecture at a glance

```
                    ┌──────────────────────────────┐
                    │  Orchestrator (Python code,   │  deterministic: no LLM
                    │  not an LLM)                  │  spawns agents, enforces budgets,
                    └──────────────┬───────────────┘  logs tokens, writes runs/
                                   │
        1. MAP           ┌─────────▼─────────┐
                         │   Cartographer     │  reads code + docs → "map" of modules,
                         └─────────┬─────────┘  public functions, documented contracts
                                   │ map.json (shared, compact)
        2. HUNT (parallel)  ┌──────┼──────┬──────────┐
                    ┌───────▼┐ ┌───▼────┐ ┌▼───────┐ ┌▼────────┐
                    │Boundary│ │ Logic  │ │ Errors │ │  State  │   specialist hunters
                    │ hunter │ │ hunter │ │ & None │ │ & data  │   (one per bug class
                    └───┬────┘ └───┬────┘ └───┬────┘ └───┬─────┘    × module shard)
                        └──────────┴────┬─────┴──────────┘
                                        │ candidates.json
        3. TRIAGE              ┌────────▼────────┐
                               │     Triager      │  merges duplicates, ranks, caps the count
                               └────────┬────────┘
                                        │ one task per candidate
        4. PROVE (parallel)   ┌─────────┼─────────┐
                         ┌────▼───┐ ┌───▼────┐ ┌──▼─────┐
                         │ Prover │ │ Prover │ │ Prover │   writes a pytest test; may run it
                         └────┬───┘ └───┬────┘ └──┬─────┘   on the CURRENT (buggy) code only
                              └─────────┼─────────┘
        5. CHECK                ┌───────▼───────┐
                                │    Skeptic     │  maker-checker: is the asserted behavior
                                └───────┬───────┘  really the *documented* intended one?
                                        │ (rejections go back to the prover, max 2 rounds)
        6. REPORT               ┌───────▼───────┐
                                │    Reporter    │  final report: proven / unproven / rejected
                                └───────┬───────┘
                                        │
     ═══════════ agents stop here; nothing below is visible to them ═══════════
                                        │
        7. GRADE               ┌────────▼────────┐
                               │  Grader (script) │  runs each test against the original and
                               └─────────────────┘  single-bug versions; scores against the key
```

Lecture patterns used: **orchestrator-worker** (code orchestrator), **sequential** stages with quality gates, **concurrent** fan-out in Hunt and Prove, and a **maker-checker loop** (Prover ↔ Skeptic).

## Agent roster

All agents return **JSON matching a schema** (in `agents/schemas/`). Free-text output is a failure.
Each agent's full prompt lives in `agents/<name>.md` and is versioned. The run records which prompt version was used.

### 1. Cartographer (1 instance)
- **Job:** read the target's source and docs (README, docstrings) and produce a compact map: modules, public functions and signatures, and the **documented contract** of each function (what it promises).
- **Why separate:** hunters get the compressed map plus only their shard, not the whole library. This is context isolation.
- **Tools:** read files. No execution.
- **Output:** `map.json`

### 2. Hunters (one per bug class × module shard, in parallel)
| Specialist | Looks for |
|---|---|
| Boundary | off-by-one, `<` vs `<=`, empty inputs, slicing, ranges |
| Logic | wrong operator, swapped `and`/`or`, inverted conditions, wrong variable |
| Errors & None | missing `None`/empty checks, wrong exception, swallowed errors |
| State & data | mutation of inputs, aliasing, wrong return value, wrong default |
- **Tools:** read files, run Python snippets on the **current** code (to poke at behavior).
- **Output:** `candidates.json`: file, function, line, description, suspected triggering input, expected vs actual behavior, and a citation of the doc or contract that is violated.
- **Rule:** a candidate must cite the documented behavior it violates. "Looks odd" is not a candidate.

### 3. Triager (1 instance)
- **Job:** merge duplicates (same function plus the same symptom), drop candidates with no contract citation, rank them, and cap the count at the budget limit.
- **Output:** `triaged.json`

### 4. Provers (one per triaged candidate, in parallel)
- **Job:** write a single **pytest** test that demonstrates the bug.
- **Tools:** read files, write the test file, run pytest **against the current (buggy) code only**.
- **Must:** the test fails on the current code for the reason claimed. The assertion encodes the *documented* behavior.
- **Output:** `proof_<id>.py` plus `proof_<id>.json` (the claim, the test file, the observed failure output).
- **Cannot see:** the original code, the held-out tests, the answer key.

### 5. Skeptic (1 per proof, maker-checker)
- **Job:** try to *reject* the proof. Does the test assert documented behavior, or just "whatever the code doesn't do"? Is the failure caused by the claimed bug or by a broken test (import error, typo)?
- **Output:** `approve` or `reject` with a reason. A rejection goes back to the Prover with feedback, for at most 2 rounds.
- **Why it matters even though we have a grader:** in real use there is no "original" to compare against. The skeptic is the system's own proxy for the grader. We measure how often the skeptic agrees with the grader.

### 6. Reporter (1 instance)
- **Job:** produce the final report: **proven** (failing test + skeptic approved), **unproven** (no failing test), **rejected** (skeptic rejected). Plain-language description per bug.
- **Output:** `report.json` and `report.md`

### 7. Grader (script, not an agent)
See `03-grading.md`. Runs after all agents finish, in a separate process with access to the sealed answer key.

## State files and compaction (long-running agents)
Student requirement (PROMPT_LOG 013): every subagent auto-compacts at **300k tokens** and keeps its own state file to re-read afterwards (D-019).

Implemented in `harness/agent_runner.py`:
- **Two folders per agent.** The *workspace* (its working directory) is a temp folder **outside the repo**, so this project's `CLAUDE.md`, specs and sealed answer key can never load into its context. The *record* folder `runs/<run_id>/agents/<agent_id>/` gets the prompt, raw output, `usage.json`, `compactions.jsonl` and a final copy of `NOTES.md`.
- **Compaction at 300k:** every agent is launched with `claude -p --autocompact 300000`. The CLI's minimum is 100k.
- **State file:** `NOTES.md` in the workspace, with Goal / Plan / Done / Findings so far / Next. A fixed "state file protocol" block is appended to every agent's system prompt (`--append-system-prompt`): create it first, update it after every meaningful step, and trust it after a compaction.
- **Re-read is enforced, not just requested:** a `SessionStart` hook with matcher `compact` (`harness/hooks/after_compact.py`) runs right after each compaction and injects the current `NOTES.md` into the agent's context. The agent doesn't have to remember to re-read it.
- **Compactions are logged:** a `PreCompact` hook (`harness/hooks/pre_compact.py`) appends one line per compaction to `compactions.jsonl`, so the Tokens page can mark them.
- **Isolation flags:** `--setting-sources ""` (no user or project settings), `--strict-mcp-config` (no MCP servers), `--tools` / `--allowedTools` (only the role's tools), `--permission-mode dontAsk`, `--no-session-persistence`, and an optional `--max-budget-usd` cap.
- **Proof it works:** `harness/demo_compaction.py` runs a cheap agent at the 100k minimum on a task that overflows it. It passes only if a compaction was logged, `NOTES.md` was re-injected, and the final answer still contains facts that were only kept in `NOTES.md`.

This is the "save the plan to memory" idea from the lecture's Research system.

## How agents are specified (the process; this is reported on the site)
1. **Role card first**: job, inputs, outputs, tools, forbidden actions, in this file.
2. **JSON schema** for the output, in `agents/schemas/`.
3. **Prompt file** `agents/<name>.md`, written from the role card. Versioned: `v1`, `v2`, ...
4. **Dry run** on a tiny fixture with 1 known bug, to check that the output parses and the role is followed.
5. **Change only through the iteration loop**: each prompt change records which weakness it targets (`04-experiment.md`).

## Runner (open decision; see DECISIONS.md D-008)
The orchestrator calls agents through one `run_agent(name, prompt_version, inputs, tools, budget)` function, so the backend can be swapped:
- **Option A: Claude Code headless (`claude -p`, JSON output).** Uses the student's Claude subscription. Its JSON output reports token usage and cost per call. It needs the Claude Code CLI installed.
- **Option B: Claude API (Anthropic SDK).** Needs an API key with credits. Usage is reported per call.
Both give per-call token counts, which is all `04-experiment.md` requires.
