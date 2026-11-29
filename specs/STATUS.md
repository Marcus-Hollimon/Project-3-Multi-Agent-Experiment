# STATUS — read this first after a compact or a clear

**Last updated:** 2026-11-29
**Current phase:** 2 — Benchmark. Specs approved (D-014). Claude CLI is signed in and works headless. Library picked (D-009: humanize, tabulate secondary). Site stack decided (D-013: React + Vite + Recharts, visual-first). Models fixed (D-015: Sonnet 5.5, effort medium, for every agent and the baseline). `benchmark/inject.py` works with operator balancing (D-020); 5 seeds each give 20 valid bugs. Subagent runner `harness/agent_runner.py` compacts at 300k with NOTES.md re-injection (D-019), verified live. Historical bugs mined (D-021): 8 real 2026 fixes reverted into the separate variant `humanize-4.17.0-hist` (built locally, git-ignored, not sealed). No injected benchmark is built yet (seed-1 build was deleted after the sampling change). **Next:** (1) dev fixture `inject.py --seed 0 --count 3 --id humanize-dev`; (2) pick the official injected seed and build it; (3) write `benchmark/seal.py`: sha256 of each manifest and of a deterministic archive of each sealed folder → commit `benchmark/SEAL.txt` before any agent run; (4) Phase 3 grader.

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
- **Last exchange:** PROMPT_LOG entry 014. The next entry is 015.

## Done
- Project chosen: proof-backed bug hunt (D-005)
- Git and Python 3.13 installed; repo created and pushed (`origin/main`)
- Specs drafted: `00-overview`, `01-agents`, `02-benchmark`, `03-grading`, `04-experiment`, `05-site`, `DECISIONS`

## Next
1. ~~Student reviews the specs~~ done (D-014)
2. ~~Runner sign-in~~ done: `claude.exe` at `%LOCALAPPDATA%\Microsoft\WinGet\Packages\Anthropic.ClaudeCode_Microsoft.Winget.Source_8wekyb3d8bbwe\claude.exe` returns `is_error: false` with usage
3. Phase 2: ~~survey and pick library (D-009)~~ → ~~vendor humanize 4.17.0~~ → ~~write `benchmark/inject.py` + self-tests (11 passing)~~ → find historical bugs → build and seal the benchmark
4. Phase 3: harness (orchestrator skeleton, grader and its fixture tests, token logging). Already done early: `harness/agent_runner.py` (headless call, 300k compaction, NOTES.md hooks, usage.json) and its live check `harness/demo_compaction.py` (evidence in `runs/_checks/`)

## Open questions
- arith_off_by_one (mean 1.4) and wrong_constant (1.6) are borderline low; not flagged under the "<2 in most seeds" rule. Revisit if a later spread flags them.
- How the runner supports earlier auto-compaction (verify in Phase 3)

## Phase checklist
- [x] 1 Specs drafted
- [x] 1 Specs approved by student
- [ ] 2 Benchmark built and sealed
- [ ] 3 Harness and grader, with self-tests passing
- [ ] 4 Agents v1 and the first evaluated run
- [ ] 5 Iterations
- [ ] 6 Baseline and ablations
- [ ] 7 Site live on GitHub Pages
- [ ] 8 Summative evaluation
