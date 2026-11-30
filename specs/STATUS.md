# STATUS — read this first after a compact or a clear

**Last updated:** 2026-11-29
**Current phase:** 3 — Harness, iterating on the dev fixture. Iteration 1 (prompts v2) is **kept**: recall 0.667 → 1.0 in 3 of 3 runs; precision mean 0.69 (0.33–1.0), with the drop driven by real pre-existing `inf` crashes in humanize, now labelled separately (D-030); about $1.48 per run. See `specs/ITERATIONS.md`. D-031 (student): the site shows precision both officially and excluding possible pre-existing bugs. **Single-agent baseline built (D-032); prompt v2 requires coverage (D-033, student).** 85 self-tests. Dev checks: `single-v1` found 3/3 for $0.22 but never opened `i18n.py`; `single-v2` (`runs/single-v2-humanize-dev-20261129-130451`) read all 5 modules, found 3/3, precision 1.0, $0.22, 79 s. The dev fixture cannot separate the systems. **Official team runs done (3/3, tier 1, 20 bugs):** recall 0.70 / 0.65 / 0.40 (mean 0.58), precision 0.93 / 1.0 / 1.0, 0 false positives, $1.87 / $2.47 / $1.74 (mean $2.03). Ablations built (D-034, `--generalist`, `--no-prover`, `harness/grade_claims.py`); 87 self-tests. **Official tier-1 runs complete** (15 runs: team, single, no-skeptic, generalist, no-prover; ×3 each), tabulated in `specs/RESULTS.md` by `harness/compare.py`. Headline: the single agent matches the team (recall 0.60 vs 0.58, 0 false positives each) at ~1/8 of the cost; no-prover made no false alarms; generalist ≥ specialists. **Tier 3 (historical, 8 bugs) done:** team recall 0.17 vs single 0.125 (overlapping ranges), team 0 false positives vs single 0.33, $1.53 vs $0.49. **React site built** (`site/`, 12 pages, D-035): data from `harness/build_site_data.py` (re-run it and commit `site/public/data` after any new run), preview with `.claude/launch.json` → `site-preview`, deploy workflow `.github/workflows/pages.yml`. **Site live** at https://marcus-hollimon.github.io/Project-3-Multi-Agent-Experiment/ (Pages enabled, Source: GitHub Actions; every push touching `site/**` redeploys). **Reveal done** (afb0e6f, D-036): sealed/, build/ and oracle self-checks committed; `seal.py --verify` passes on a fresh clone; the Benchmark page shows the answer key and per-bug results, summarized in `specs/RESULTS.md`. **Next:** summative evaluation polish.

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
- **Last exchange:** PROMPT_LOG entry 030. The next entry is 031.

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
- [ ] 3 Harness and grader, with self-tests passing (all built; first live dry run done; iterating prompts on the dev fixture)
- [ ] 4 Agents v1 and the first evaluated run
- [ ] 5 Iterations
- [ ] 6 Baseline and ablations
- [x] 7 Site live on GitHub Pages
- [x] 7 Reveal: answer key committed and seal verified
- [ ] 8 Summative evaluation
