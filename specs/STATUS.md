# STATUS — read this first after a compact or a clear

**Last updated:** 2026-11-29
**Current phase:** 8 — Summative evaluation done (2026-11-30, D-037/D-038, `specs/SUMMATIVE.md`, site page Conclusions). All official runs, the reveal and the site are complete. Earlier detail is in the Done list, `specs/RESULTS.md` and `specs/ITERATIONS.md`. **Headline:** proofs gave the team 0 false positives on tier 1, but one agent tied it on recall (0.60 vs 0.58) at ~1/9 of the cost; specialist hunters duplicated each other (67% of candidates), and 2 generalists located as many bugs. Development tokens are on the Tokens page (`harness/dev_tokens.py`). **Clean controls run (D-039):** 3 team runs on the unmodified library gave 0, 5, 0 proven alarms; the 5 are one OverflowError crash on huge integers. The student reviewed them as a **real upstream bug** (PROMPT_LOG 034), so the criterion is met: 3 of 5 success criteria met, 2 not met (team recall 0.58 < 0.6; did not beat the single agent). **Iteration 2 (2026-12-02, D-040):** `multi-v3` (generalist hunters + a second prover) on a fresh sealed benchmark `humanize-4.17.0-t1-s20261202`: recall v2 0.733, v3 0.717, single 0.683; v3 35% cheaper; reverted by its rule. Revealed; seal verifies. **D-041:** most v2 runs had 4 specialists + 1 generalist per shard (default-list bug, now fixed). **Next:** the student reviews the site and deck and checks with the teacher; then any fixes they ask for.

## Resume brief (context that isn't written down anywhere else)
- **Student:** Marcus Hollimon (GitHub `Marcus-Hollimon`). Repo: https://github.com/Marcus-Hollimon/Project-3-Multi-Agent-Experiment (public, branch `main`, pushes work without a prompt). Commit identity is set per repo to the noreply email.
- **Assignment:** Project 3, Option 2: DESIGN → IMPLEMENT → TEST & EVALUATE → REFINE → ITERATE → SUMMATIVE EVALUATION. The student also requires the Project 2 carry-overs: spec-driven agentic development, a validation interface a skeptic can inspect, a timeline/contributions interface with verbatim prompts, and token usage. All of it goes on one GitHub Pages site.
- **The instructor's "critical reviewer"** is someone skeptical of AI-written code and AI-run tests: "how does a person know it works?" Every design choice should answer that.
- **Lecture deck** (`Downloads\multi-agent systems.pptx`): orchestrator-worker, sequential, concurrent, group chat / maker-checker, handoff, magentic; multi-agent costs 3–10x the tokens; use it only when it overcomes a single-agent limit (parallelism, context isolation, specialization). Cite these concepts on the site.
- **Standing order (PROMPT_LOG 014):** Claude writes its own `/compact` text whenever suitable, unasked (also in `CLAUDE.md` and Claude's memory). The student is fine with their Windows username appearing in the repo.
- **Student preferences:** compact, don't clear. Wants subagents to survive auto-compaction (NOTES.md state files). Log every exchange verbatim in `PROMPT_LOG.md`. Track tokens (agreed once shown it's easy). Wants plain explanations and real options, and pushes back when an idea doesn't fit the brief (rejected the social deduction game for that reason).
- **Ideas considered and rejected** (useful for the Critiques page and "why this problem"): social deduction game, fact-check swarm, exam generator, code translator, stock panel, data-cleaning pipeline, test-the-tests auditor, hallucinated-dependency checker, requirements checker, accessibility auditor, and others. See PROMPT_LOG entries 001–004.
- **Machine:** Windows 11, PowerShell 5.1. Installed through winget: Git 2.56.1, Python 3.13.17, Claude Code CLI 2.1.332, Node.js 26.13.1 LTS (npm 11.20.0). Full paths are in `CLAUDE.md`. `gh` is **not** installed. A new shell is needed for PATH changes.
- **Headless cost note:** a trivial `claude -p` call on haiku cost $0.0032 and loaded ~43k tokens of cached context (Claude Code's own system prompt). Each agent call pays this fixed overhead; count it in budgets.
- **Survey clones** were in the session scratchpad (temporary). humanize 4.17.0 is now vendored in `benchmark/vendor/` (D-018). Historical-bug mining needs the full git history: `git clone --filter=blob:none https://github.com/python-humanize/humanize` into a scratch folder, then `benchmark/historical.py --repo <clone>` (rebuild takes ~2 min; the output is deterministic given the tag).
- **Project venv:** `.venv\Scripts\python.exe` has pytest 9.2 + freezegun only (humanize deliberately NOT installed; tests use `PYTHONPATH=<copy>/src`).
- **Injector facts:** 253 candidate sites in 25 of humanize's 37 functions, so one-bug-per-function caps a variant near 20–25 bugs. ~4 s per candidate. Spread over seeds 1-5 is in `benchmark/spread.json`. Avoid printing `sealed/` contents into the conversation; use `build/<id>/summary.json` (location-free).
- **Last exchange:** PROMPT_LOG entry 046. The next entry is 047.
- **Presentation (2026-12-02):** `presentation/Proof-Backed-Bug-Hunt.pptx`, PDF copy `presentation/Proof-Backed-Bug-Hunt.pdf` (exported with LibreOffice, installed 2026-12-02), built by `presentation/build_deck.js` (`cd presentation; npm install; node build_deck.js <path to the pptx skill's apply_theme.js>`, with NODE_PATH set to `presentation/node_modules`). Iteration 2 slides added.
- **5-minute talk (2026-12-07, D-042):** `presentation/Proof-Backed-Bug-Hunt-5min.pptx` and `.pdf` (7 slides, "In plain words" box on each), built by `presentation/build_short.js` (same command as above); practice script `presentation/SCRIPT-5min.md`. Each slide has an "ON THE SITE" tag and site directions in its notes (entry 045). Student presents on 2026-12-08.

## Done
- Project chosen: proof-backed bug hunt (D-005)
- Git and Python 3.13 installed; repo created and pushed (`origin/main`)
- Specs drafted: `00-overview`, `01-agents`, `02-benchmark`, `03-grading`, `04-experiment`, `05-site`, `DECISIONS`

## Next
1. ~~Student reviews the specs~~ done (D-014)
2. ~~Runner sign-in~~ done: `claude.exe` at `%LOCALAPPDATA%\Microsoft\WinGet\Packages\Anthropic.ClaudeCode_Microsoft.Winget.Source_8wekyb3d8bbwe\claude.exe` returns `is_error: false` with usage
3. Phase 2: ~~survey and pick library (D-009)~~ → ~~vendor humanize 4.17.0~~ → ~~write `benchmark/inject.py` + self-tests (11 passing)~~ → ~~find historical bugs~~ → ~~build and seal the benchmark~~ done (SEAL.txt)
4. Phase 3: harness (orchestrator skeleton, grader and its fixture tests, token logging). Already done early: `harness/agent_runner.py` (headless call, 300k compaction, NOTES.md hooks, usage.json) and its live check `harness/demo_compaction.py` (evidence in `runs/_checks/`)

## Open questions
- arith_off_by_one (under 2 in 3 of 6 seeds, 0 in the official build) and wrong_constant (2 of 6) are borderline low; not flagged under the pre-set "<2 in more than half the seeds" rule. **Closed (PROMPT_LOG 016): the student keeps the rule; the official build stands.**
- How the runner supports earlier auto-compaction (verify in Phase 3)
- ~~Pre-existing upstream bugs~~ **Closed (PROMPT_LOG 020, D-030):** the student chose to relabel them `fails_on_original` and list them separately; credit unchanged.

## Phase checklist
- [x] 1 Specs drafted
- [x] 1 Specs approved by student
- [x] 2 Benchmark built and sealed
- [x] 3 Harness and grader, with self-tests passing (all built; first live dry run done; iterating prompts on the dev fixture)
- [x] 4 Agents v1 and the first evaluated run
- [x] 5 Iterations
- [x] 6 Baseline and ablations
- [x] 7 Site live on GitHub Pages
- [x] 7 Reveal: answer key committed and seal verified
- [x] 8 Summative evaluation
