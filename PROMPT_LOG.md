# Project 3 — Prompt Log

A record of every exchange between the student and Claude (Claude Code, model Opus 5.5).
Each entry has a timestamp, the student's prompt (verbatim), and a summary of what Claude did and answered.
This file is meant to become the data source for the project-timeline / contributions web page later.

---

## Entry 001 — 2026-11-29 — Phase: Brainstorming

### Student prompt (verbatim)

> @"C:\Users\junni\Downloads\multi-agent systems.pptx"
> I have this assignment for this task, that will of course need a github. Use the screenshot to connect to it. We first need to come up with a good idea that makes a multi-agent workflow worth using. Keep track of each back and forth prompt AND token usage. Project 3 (the one I am working on right now):
>
> [Pasted: Project 3 brief, option 2 — multi-agent pipeline. Sections: DESIGN, IMPLEMENT, TEST AND EVALUATE, REFINE, ITERATE, SUMMATIVE EVALUATION.]
>
> END OF PROJECT 3 TEXT. Now this is text from the past project, project 2 that I think is still relevant here and must be done, despite not being explicitly stated. Definitely referring to the validation, and proving to someone else it works. Definitely keep track of prompts as well, just as back up in case she might want it this time around as well. DO NOT track tokens. I think with multi-agent that's just a hassle, if you think it's easy then we can do it, there is nothing here in project 3 saying we have to, but if you think it's easy the sure. We will spend the beginning of this brainstorming something good for multi-agent layout a variety of options. She said multi-agent is quite token expensive, and that it works best on like tasks that can be done in parallel? Regardless give me some ideas for something worth making a multi-agent workflow for.
>
> [Pasted: Project 2 excerpts — (1) agentic, spec-driven development with Claude Code; (2) validation web interface for tests; (3) contribution/timeline web interface with timestamps and stored Q&A; (4) token-usage web interface.]
>
> END OF PROJECT 2 TEXT. Also one more thing I want to note. I prefer compacting to clearing, I heard in some workflows you can make the subagents autocompact at certain points and continue, I would like to do that if possible, I heard it was from some top performer at a hackathon. Alright. That's the end of this ridiculously long prompt.

### What Claude did

- Read all 62 slides of `multi-agent systems.pptx` (lecture: orchestrator-worker, sequential, concurrent, group chat / maker-checker, handoff, magentic patterns; when to use and avoid multi-agent; "3-10x more tokens than single agent").
- Checked the deck's only image-only slide (61): it is the pattern comparison table, not a GitHub screenshot. No screenshot was attached, so the GitHub repo is not connected yet.
- Checked the machine: `git`, `gh` (GitHub CLI), Python and Node are **not installed**. These are needed before we can clone the repo or run code.
- Created this prompt log.

### Claude's response (summary)

- Recommended tracking tokens after all: it is nearly free (Claude Code transcripts and the Claude API both report token counts per call), and "multi-agent cost vs single-agent cost" is one of the strongest pieces of evidence for the DESIGN and EVALUATE sections.
- Proposed 6 project ideas, ranked by: real parallelism, measurable ground truth (so results can be proven to a skeptical reviewer), and room for weakness → refine iterations.
- Recommended the top pick: a code-review "bug hunt" swarm tested on code with deliberately planted bugs.
- Explained subagent auto-compaction and the "state file" pattern that makes it safe.
- Asked for: the GitHub screenshot / repo URL, and the student's pick of idea.

---

## Entry 002 — 2026-11-29 — Phase: Brainstorming

### Student prompt (verbatim)

> [Screenshot: empty GitHub repo `Marcus-Hollimon/Project-3-Multi-Agent-Experiment`, public, HTTPS URL https://github.com/Marcus-Hollimon/Project-3-Multi-Agent-Experiment.git]
> Use this folder i suppose. Give me some more ideas. Think expansively.

### What Claude did

- Recorded the repo URL. The repo is empty, so it will be created locally with `git init` and pushed once git is installed (git is still missing on this machine).
- Generated a wider set of ideas (games and simulations, creative work, personal and student life, science and data, adversarial and red-team), each tagged with its orchestration pattern and how it could be evaluated.

### Claude's response (summary)

- 15 more ideas grouped by theme, with a shortlist of the 4 strongest across both rounds.
- Next steps: pick an idea, install git, push the first commit.

---

## Entry 003 — 2026-11-29 — Phase: Setup + Brainstorming

### Student prompt (verbatim)

> Download git for me. also for the social deduction game how exactly does it fulfill the criteria of project 3. I would love to do it only if it can actually fulfill the project.

### What Claude did

- Installed Git for Windows 2.56.1 with `winget install --id Git.Git` (the installer was downloaded from the official git-for-windows GitHub release and its hash was verified). Verified with `git --version`.
- The first attempt failed with a winget source cache error; the retry also accepted the Microsoft Store source's terms through a command-line flag.
- Mapped the social deduction game onto every section of the Project 3 brief, plus the Project 2 carry-overs (validation, timeline, tokens).

### Claude's response (summary)

- The game fulfills every section. The key point: hidden roles *require* separate agent contexts, which gives the strongest possible answer to "why multi-agent instead of single-agent".
- Proposed measurable metrics (secret leaks, rule violations, deduction accuracy, win-rate balance, tokens per game) and a likely weakness → refinement sequence.
- Named the honest risks (randomness needs many games, so cost; "it's just a game" critique) and how to handle them.

---

## Entry 004 — 2026-11-29 — Phase: Brainstorming

### Student prompt (verbatim)

> I think bug-hunt makes more sense unfortunately. Project 3 the critical reviewer was always in the context of someone who is skeptical of A.I. code and methods and it's testing and how a person knows it works. This is a fun idea, but I think bug-hunt is probably might be the best here... give me just a few more ideas before we just do the bug hunt. It says "problem" making me think it has to be an actual issue that needs to be solved or something, or what is made has to be a solution to something that exists?? Give me some more ideas based on my thoughts so far.

### Student decision / reasoning (recorded as student contribution)

- Rejected the social deduction game: the course's "critical reviewer" is someone skeptical of AI code, its testing, and how a person knows it works. The project should speak to that.
- Read "problem" in the brief as a real-world problem that needs solving.

### Claude's response (summary)

- Agreed that "problem" should be read as a real, existing pain point. Gave 5 ideas in the AI-code-trust space, each graded by a machine-computed answer key (tests, mutation score, package registries) instead of AI judgment.
- Recommended combining the bug hunt with the "evidence, not opinion" principle: an agent's finding only counts when an executable test proves it.

---

## Entry 005 — 2026-11-29 — Phase: Design

### Student prompt (verbatim)

> Proof-backed bug hunt looks good. Let's do that. We want a site maybe on github pages that can visual display this, our findings, my prompts(and your responses), etc. (everything). With an intutive design used to appeal to a skeptical person and fully justifies the multi-agent approach. Now.. what exactly will be being bug hunted?

### Student decisions (recorded as student contribution)

- **Project chosen: Proof-backed bug hunt.**
- Deliverable: a GitHub Pages site showing everything (findings, prompts and responses, and so on), designed for a skeptical reviewer and justifying the multi-agent approach.

### Claude's response (summary)

- Proposed the hunt target: small, real, well-tested open-source Python libraries, with bugs from three sources: (1) real historical bugs, made by reverting real fixes; (2) bugs injected by a deterministic mutation script, with no AI involved; (3) clean "control" code that has no bugs, to measure false alarms. The answer key stays hidden from the agents.
- Defined what counts as proof: a test that fails on the buggy code and passes on the original code, run by a script rather than judged by an AI.
- Flagged the "the model memorized this library" critique and how the design handles it.
- Python needs to be installed next.

---

## Entry 006 — 2026-11-29 — Phase: Setup

### Student prompt (verbatim)

> Yes, use this

### Student decisions (recorded as student contribution)

- Approved the target design: real Python libraries; historical, injected and control bugs; a hidden answer key; proof = a test that fails on the buggy code and passes on the original.
- Picked `C:\Users\junni\Claude Folder` as the permanent location.

### What Claude did

- Installed Python 3.13.17 with `winget install --id Python.Python.3.13` (official python.org installer, hash verified).
- Created the project folder `Project-3-Multi-Agent-Experiment` inside the chosen folder, ran `git init -b main`, and added the GitHub remote `origin`.
- Moved this prompt log into the project and added `README.md` and `.gitignore`.
- Found that git has no author name or email configured. Commits are needed, so Claude asked the student which identity to use: a public repo shows the commit email.

---

## Entry 007 — 2026-11-29 — Phase: Setup

### Student prompt (verbatim)

> GitHub private email

### What Claude did

- Looked up the public GitHub account ID through the GitHub API to build the noreply address.
- Set the git identity **for this repo only**: name "Marcus Hollimon", email `258990119+Marcus-Hollimon@users.noreply.github.com`.
- Made the first commit (README, .gitignore, PROMPT_LOG) and pushed it to `origin/main`.

---

## Entry 008 — 2026-11-29 — Phase: 1 Specs

### Student prompt (verbatim)

> Write the specs

### What Claude did

- Checked how agents could be run: neither the Claude Code CLI nor an Anthropic API key is present, so the runner is left as open decision D-008.
- Wrote `CLAUDE.md` (project rules for Claude: verbatim prompt logging, decision log, no AI in grading, append-only runs, token recording, compaction protocol).
- Wrote the specs in `specs/`:
  - `00-overview.md`: the problem (noisy AI reviewers, trust); four reasons for multi-agent, each paired with a test; success criteria (precision ≥ 0.9, recall ≥ 0.6 on injected bugs, ≤ 1 control false alarm, beat the single-agent baseline); phases.
  - `01-agents.md`: code orchestrator; Cartographer → 4 specialist Hunters (parallel) → Triager → Provers (parallel) ↔ Skeptic (maker-checker) → Reporter; script Grader; NOTES.md state files for compaction; the 5-step agent-specification process.
  - `02-benchmark.md`: library selection criteria and candidates; historical, injected and control bugs; mutation operators; validity filter; visible vs hidden files; answer-key format; commit-reveal sealing.
  - `03-grading.md`: finding states, oracle checks (buggy / original / single-bug versions), verdicts, metrics, at least 3 runs per configuration, grader self-tests.
  - `04-experiment.md`: run records, single-agent baseline, three ablations, iteration format, token tracking, budgets.
  - `05-site.md`: 12 pages for a skeptical reviewer.
  - `DECISIONS.md` (D-001 to D-012, marking student vs Claude decisions) and `STATUS.md` (the compaction anchor).
- Committed and pushed.

### Claude's response (summary)

- Summarized the design and highlighted the decisions needing student input: runner backend (D-008) and review of the agent roster and success criteria.

---

## Entry 009 — 2026-11-29 — Phase: 1 Specs

### Student prompt (verbatim)

> Claude Code headless. I will read through all these on my own time, my next prompt will take a while.

### Student decisions (recorded as student contribution)

- D-008: agents run through Claude Code headless on the student's subscription.
- The student will review all specs offline before the next step.

### What Claude did

- Installed the Claude Code CLI 2.1.332 with `winget install --id Anthropic.ClaudeCode` (official download, hash verified).
- Test call `claude -p ... --output-format json` ran, and the JSON includes the `usage` and `total_cost_usd` fields the token tracking needs. It returned "Not logged in", so the student has to sign in once.
- Updated `DECISIONS.md` (D-008 closed) and `STATUS.md`. Committed and pushed.

---

## Entry 010 — 2026-11-29 — Phase: 1 Specs (pre-compact)

### Student prompt (verbatim)

> Write your own compact text, so when I'm back after reading those files i don't have to deal with a cold cache.

### What Claude did

- Added a "Resume brief" to `specs/STATUS.md` with the conversation context that isn't in any other file: the student's preferences, the instructor's reviewer framing, lecture concepts, rejected ideas, machine setup, and the next log entry number.
- Wrote a ready-to-paste `/compact` instruction for the student, and explained what compacting can and can't do about a cold cache.
- Committed and pushed.

---

## Entry 011 — 2026-11-29 — Phase: 1 Specs → 2 Benchmark

### Student prompt (verbatim)

> Alright I have read through all the files and I agree. Let's go do it. But one thing. For the github page, feel free to use react (or whatever else) to make a fun, easy to use, intutitive site. Keep things digestible, and try not to through straight word salad and data at the person's face. Cleanly separate each thing. Also really try and use data visualization, that is so much easier to read and digest than reading through all this. Alright. Let's go.

### Student decisions (recorded as student contribution)

- Approved all Phase 1 specs (D-014).
- Site direction: React (or similar) allowed; fun, intuitive, digestible; no walls of text or raw data; cleanly separated sections; heavy use of data visualization (D-013).

### What Claude did

- Confirmed the Claude CLI is signed in: a headless test call returned `is_error: false` with token usage ($0.0032 on haiku, about 43k tokens of cached context per call).
- Rewrote the site spec's tech section and added a "Student direction" section to `specs/05-site.md`: React + Vite + TypeScript, Recharts, deployed by GitHub Actions; chart first, one idea per card, stat tiles, interactive filters, one featured bug animated through the pipeline, a fixed color and icon per agent, and a planned visual for every page.
- Installed Node.js 26.13.1 LTS with `winget install --id OpenJS.NodeJS.LTS` (official nodejs.org installer, hash verified).
- Surveyed the six candidate libraries: cloned each, measured source and test size, license and fix commits that touch tests, and ran the test suites of the top two on Windows. Results are in `specs/02-benchmark.md`.
- Picked `humanize` 4.17.0 as the primary library and `python-tabulate` as the secondary (D-009), with the student able to veto.
- Updated `DECISIONS.md` (D-009, D-013, D-014), `STATUS.md` and `CLAUDE.md`. Committed and pushed.

### Claude's response (summary)

- Explained the library pick and the site plan, and asked whether to go ahead with the mutation script (`benchmark/inject.py`) next.

---

## Entry 012 — 2026-11-29 — Phase: 2 Benchmark

### Student prompt (verbatim)

> This seems good, if it's too easy for these powerful models, we can up the difficulty. Also let's make the subagents, sonnet 5.5 on medium. What do you think about that. Otherwise continue!

### Student decisions (recorded as student contribution)

- Accepted humanize as the library (D-009 stands).
- All subagents run Sonnet 5.5 at medium effort (D-015).
- If the benchmark is too easy, raise the difficulty (D-016).

### What Claude did

- Checked the headless CLI: `--model` and `--effort` flags both exist, so `claude -p --model claude-sonnet-5-5 --effort medium` works.
- Agreed with Sonnet 5.5 medium and added one rule: the single-agent baseline must use the same model and effort, so the comparison measures the architecture, not the model (`04-experiment.md`, D-015).
- Wrote a difficulty ladder into `02-benchmark.md` (D-016) with the "too easy" trigger fixed in advance: v1 recall ≥ 0.9 and baseline recall ≥ 0.8. Tiers: simple operators → subtler mutations → semantic/historical bugs → both libraries at once.
- Vendored humanize 4.17.0 (commit a950045) into `benchmark/vendor/` with a `VENDOR.md` note (D-018). Created `.venv` with pytest and freezegun. Git-ignored `benchmark/sealed/` and `benchmark/build/` so the answer key can't reach the public repo before the reveal.
- Wrote `benchmark/inject.py`: AST-based, seeded, no AI. Seven operators; validity filter runs humanize's 700+ tests per candidate; one bug per function; operator caps; writes the visible workspace (no tests), the sealed manifest, per-bug patches, a log of every rejected candidate, and a location-free summary.
- Found that humanize's docstring examples run as tests and are visible to agents, so a bug now counts only if a hidden test catches it (D-017).
- Wrote `benchmark/test_inject.py`: 11 self-tests (each operator on a known snippet, docstrings never mutated, every candidate compiles, determinism, stale edits refused). All pass.
- Built seed 1: 20 valid bugs (5 bool swaps, 5 negations, 5 dropped guards, 2 off-by-one, 2 wrong constants, 1 return swap; 10 in time.py, 7 in number.py). Only 1 candidate was rejected as equivalent. Rebuilt the same seed to check it reproduces exactly.
- Updated `STATUS.md`, `DECISIONS.md` (D-015 to D-018). Committed and pushed.

### Claude's response (summary)

- Agreed with Sonnet 5.5 medium (with the same-model baseline rule), explained the difficulty ladder, and reported the first benchmark build. Noted that humanize's small size caps a variant near 20–25 bugs and that seed 1 has no comparison-boundary bugs.

---

## Entry 013 — 2026-11-29 — Phase: 2 Benchmark (+ early Phase 3 runner)

### Student prompt (verbatim)

> Lets leave the number of bugs random, but if a type is consistently too low, find a way to plant more. This sounds good, Commit it. But also ensure that these subagents  autocompact at let's say.... 300k tokens? If you haven't already set that feature. And of course they would have to have their own state files to reread after compacting. Continue.

### Student decisions (recorded as student contribution)

- Bug counts per type stay random; a type that is consistently too low must get more (D-020).
- Approved committing the line-ending fix.
- Every subagent auto-compacts at 300k tokens and re-reads its own state file afterwards (D-019).

### What Claude did

- Committed and pushed `.gitattributes`, which keeps the vendored library byte-exact on every OS.
- Searched the Claude CLI for compaction controls: it has a `--autocompact <tokens>` flag (minimum 100k) and `PreCompact` / `SessionStart` (matcher `compact`) hooks.
- Wrote `harness/agent_runner.py`. Each agent runs `claude -p` with Sonnet 5.5 at medium effort, `--autocompact 300000`, a state-file protocol added to its system prompt, and two hooks:
  - `after_compact.py` puts the agent's `NOTES.md` back into its context after every compaction.
  - `pre_compact.py` logs each compaction to `compactions.jsonl`.
- Isolated each agent: its workspace is outside the repo (so this project's `CLAUDE.md` and the answer key can't load), no user or project settings, no MCP servers, only the listed tools, an optional dollar cap, and token usage written to `usage.json`.
- Proved it live with `harness/demo_compaction.py` (haiku, 100k window, six long files to read). **Passed:** 3 compactions, `NOTES.md` re-injected 3 times, all 6 code words correct, $0.06. Evidence is in `runs/_checks/`.
- Found that the runner's recorded `settings.json` contained local paths with the Windows username. Changed the runner to record a redacted copy and redacted the check's copy before committing. (The username also appears in the verbatim student prompts in entries 001 and 006, which are already public; left as is under the verbatim rule.)
- Bug-type balance:
  - Changed `inject.py` to pick a bug type at random first, then a site of that type.
  - Wrote `benchmark/operator_spread.py`, which builds 5 seeds in parallel and flags types under 2 bugs in most seeds.
  - It flagged comparison boundary (mean 0.8). A probe showed 31 sites but only 18 valid mutants, in just 5 functions, which other types usually took first.
  - Added a boost (boundary bugs get first pick up to 3): the mean rose to 3.2, with no type flagged and 20 valid bugs in every seed.
- Updated `01-agents.md`, `02-benchmark.md`, `DECISIONS.md` (D-019, D-020) and `STATUS.md`. Committed and pushed.

### Claude's response (summary)

- Reported that 300k compaction with `NOTES.md` re-injection is built and verified live, and showed the before/after bug-type spread. Noted that off-by-one and wrong-constant bugs are borderline low but not flagged. Next: historical bugs, then the dev fixture, then sealing.

---

## Entry 014 — 2026-11-29 — Phase: 2 Benchmark

### Student prompt (verbatim)

> Lets continue to mining real historical bugs from humanizes's git history, you can leave my username, it's cool. After you complete that task write your own compact text. Actually you have a standing order to write your own compact text, whenever you feel it's suitable.

### Student decisions (recorded as student contribution)

- Go ahead with historical-bug mining.
- The Windows username can stay in the repo.
- **Standing order:** Claude writes its own compact text whenever it judges the moment suitable.

### What Claude did

- Saved the standing order in `CLAUDE.md` (compaction protocol), in `STATUS.md`, and in Claude's memory, so it survives compaction.
- Wrote `benchmark/historical.py` (no AI):
  - finds fix commits that change both source and tests, and reverse-applies only the source part onto the vendored 4.17.0;
  - runs the 4.17.0 suite and keeps a bug only if a test in the fix's own test file fails;
  - maps the change to functions, combines bugs newest first with one per function, and writes the same sealed layout as the injector.
- Ran it on humanize's history: 31 candidate commits → **8 kept** (all 2026 fixes, 1–19 lines each, 1–6 oracle tests each, none caught by a visible docstring example); 18 no longer apply to 4.17.0 and 5 are too large.
- Leak check: the visible `docs/` folder has no changelog, and the agents' workspace has no git history.
- Recorded D-021 (oracle rule, separate historical variant) and the results in `02-benchmark.md`. Updated `STATUS.md`. Committed and pushed.
- Wrote a ready-to-paste compact text (standing order).

### Claude's response (summary)

- Reported the 8 historical bugs and the rejection breakdown, noted that the recent fix dates help with the memorization critique, and gave the compact text.

---

## Entry 015 — 2026-11-29 — Phase: 2 Benchmark

### Student prompt (verbatim)

> continue

(Sent after a `/compact` using Claude's compact text.)

### Student decisions (recorded as student contribution)

- None new. Continue with the plan in STATUS.

### What Claude did

- Built the dev fixture `humanize-dev` (seed 0, 3 bugs, all comparison_boundary; for developing prompts and the harness, never reported).
- Fixed the official seed by rule before building: **20261129**, the build date (D-022). Seeds 0–5 were excluded because they had already been looked at. Built `humanize-4.17.0-t1-s20261129`: 20 bugs, 5 rejected as equivalent mutants.
- The official build has 0 arith_off_by_one bugs. Checked it against the pre-set low-type rule (under 2 in more than half the seeds): arith is under 2 in 3 of 6 seeds and wrong_constant in 2 of 6, so neither is flagged. Kept the build to avoid seed shopping, and listed it as an open question.
- Wrote `benchmark/seal.py`. It records the manifest hash plus tree hashes of each sealed folder and of each agent `work/` folder in `benchmark/SEAL.txt`. `--verify` re-checks them. Added 6 self-tests (`benchmark/test_seal.py`); all 17 benchmark self-tests pass. Pinned `sealed/` and `build/` as `-text` in `.gitattributes` (D-023).
- Sealed all 3 benchmarks, verified, updated `02-benchmark.md` and STATUS, and committed locally. The push was blocked by the permission check, so it waits for the student's OK.

### Claude's response (summary)

- Reported Phase 2 done: three sealed benchmarks, the seed rule, and the zero-arith caveat. Asked for an OK to push the seal (it needs a public timestamp before any agent run). Phase 3 (grader, then orchestrator) is next.

---

## Entry 016 — 2026-11-29 — Phase: 2 Benchmark

### Student prompt (verbatim)

> It's alright, no need for a stricter rule. push the seal commit to github.

### Student decisions (recorded as student contribution)

- Keep the low-type rule as it is. The official tier-1 build (0 arith_off_by_one bugs) stands.
- Push the seal commit.

### What Claude did

- Closed the open question in STATUS, logged this entry, committed, and pushed the seal to GitHub (public timestamp before any agent run).

### Claude's response (summary)

- Confirmed the push and the commit hash. Phase 3 is next.

---

## Entry 017 — 2026-11-29 — Phase: 3 Harness

### Student prompt (verbatim)

> Yes, start Phase 3

### Student decisions (recorded as student contribution)

- Start Phase 3.

### What Claude did

- Wrote the grader `harness/grade.py` (no AI). It runs every proof test against the buggy code, the original, and each original-plus-one-bug version, one pytest process per version. A plugin records whether each test failed by assertion, crashed, skipped, or failed to import. It then assigns the spec 03 verdicts and computes the metrics: recall overall and per source, precision, duplicates, unproven rate, and skeptic agreement. It refuses to overwrite a grade, since runs are append-only.
- Wrote the leak check `harness/leakcheck.py`. It flags any workspace file with the same bytes as a sealed file or a hidden test, even if renamed.
- Wrote 23 fixture tests on a toy library with two known bugs (`harness/tests/test_grade.py`), covering every verdict, timeouts, skips, metrics and the leak check. They found one real grader bug: a timed-out proof was keyed by file path instead of finding id. Fixed.
- Wrote an end-to-end self-check (`harness/selfcheck_oracle.py`). It uses humanize's own hidden tests as perfect proofs on the real sealed benchmarks, so a correct grader must reach recall 1.0.
  - The first run gave 0.7 on the official set. This exposed an over-strict first-draft rule: a crash had to come from library code, which rejected real proofs where the bug surfaced inside freezegun. It also showed that humanize skips 146 translation tests here.
  - Replaced the rule with D-024: a crash counts when the original passes, skips are ignored, and a crash that also happens on the original is a broken test.
  - The self-check now picks killing tests that pass on the original. **Result: recall 1.0 and precision 1.0 on all 3 benchmarks, all INVALID on the clean control, and every bug has a clean oracle test.**
- Kept the superseded check runs, marked with `INVALID.json`.
- Noticed the check folders name the bugs' killing tests, so they are git-ignored until the reveal (D-025).
- Updated spec 03, DECISIONS (D-024, D-025) and STATUS. Committed.

### Claude's response (summary)

- Reported the grader, its tests, the end-to-end result and the two things the self-check caught. Next: agent schemas, v1 prompts, and the orchestrator.

---

## Entry 018 — 2026-11-29 — Phase: 3 Harness

### Student prompt (verbatim)

> Push and continue

### Student decisions (recorded as student contribution)

- Push the grader commit and continue with the orchestrator.

### What Claude did

- Pushed the grader commit.
- **Agent sandbox (D-027).** Agents need a shell to run Python, and a shell could read the sealed key or `pip install` the original humanize.
  - Added `--restricted` to every agent, and a PreToolUse guard hook (`harness/hooks/guard.py`) that keeps all tools inside the workspace, blocks installs, git and network use, and logs every tool call. It has 26 unit tests.
  - Live check (`harness/demo_guard.py`, Haiku): with a decoy secret next to the workspace, 5 of 5 read attempts were denied, the secret never leaked, cost $0.002.
- **Agent contracts.** Wrote JSON schemas for every agent output (`agents/schemas/`) with a small validator (`harness/schema.py`), and v1 prompts for cartographer, hunter (one template, 4 specialists), triager, prover and skeptic (`agents/*.v1.md`).
- **Orchestrator (`harness/orchestrate.py`).** Stages map → hunt (parallel) → triage → prove ↔ skeptic (parallel per candidate, 2 rejection rounds) → report.
  - Each agent gets a fresh, leak-checked workspace outside the repo.
  - Outputs are schema-checked, with one repair attempt.
  - Every proof is re-run by code on a fresh copy before any skeptic sees it (D-028).
  - The report is assembled by code (D-026).
  - Budget caps, token roll-up by stage and role, and a full config record (git commit, seal and prompt hashes).
- Five offline tests drive the whole pipeline with scripted fake agents on the toy library (schema repair, duplicates, skeptic reject → approve, pre-check catching a passing test, cannot-prove, budget cap, append-only, no-skeptic ablation), then grade it: recall 1.0, precision 1.0. All 71 self-tests pass.
- Updated spec 01, DECISIONS (D-026 to D-028) and STATUS. Committed and pushed.

### Claude's response (summary)

- Reported the sandbox, contracts and orchestrator. Asked the student to approve the first live Sonnet dry run on `humanize-dev`, which spends real usage.

---

## Entry 019 — 2026-11-29 — Phase: 3 Harness

### Student prompt (verbatim)

> Let's do that first live run!

(with a screenshot of Claude's paragraph proposing the first live run)

### Student decisions (recorded as student contribution)

- Approved the first live Sonnet dry run on the dev fixture.

### What Claude did

- **Ran** `harness/orchestrate.py --benchmark humanize-dev --grade` (v1 prompts) → `runs/multi-v1-humanize-dev-20261129-120558`.
  - Mechanics: 23 agent calls, $1.60, 4.4 min, 0 schema errors, 0 compactions, 5 agents used NOTES.md.
  - Funnel: 17 raw candidates → 6 triaged → 3 proven, 3 unproven.
  - Grade: recall 2/3, precision 2/3. 2 true positives, 1 INVALID_PROOF, 0 false positives.
- **Diagnosed "contract laundering".** The Cartographer wrote a threshold it saw in the code into map.json and labeled it "docstring"; the real docstring says nothing like it. The prover trusted the map and gave up on that candidate.
  - Wrote prompts v2 for all five roles: contracts must come from written text; map.json is a summary that may be wrong; a clearly implied expectation is acceptable if explained.
  - v2 is now the default (`--prompt-version` selects another). Recorded as iteration 1 in the new `specs/ITERATIONS.md`, with the result pending 3 v2 runs.
- **Fixed guard false positives (D-029).** 9 of 11 denials were harmless commands (`...` and `~l.617` in text, the agent's own saved tool output).
  - The rules were narrowed and the real denials replayed: real path uses are still blocked.
  - 8 new tests; 79 self-tests pass; the seal verifies.
- Found that T-004 is a real upstream behavior (`naturaltime(inf)` crashes on the original too). The grader correctly doesn't credit it but labels it `broken_test`. Raised as an open question.
- Updated spec 01, DECISIONS (D-029), STATUS. Committed.

### Claude's response (summary)

- Reported the run, the laundering diagnosis and the v2 fix. Asked to push and run v2 three times on the dev fixture (about $5), and asked how to treat pre-existing upstream bugs.

---

## Entry 020 — 2026-11-29 — Phase: 3 Harness

### Student prompt (verbatim)

> relabel it, if it found a different type of bug that should be noted separately. Push and continue!

(followed by a stray message: "w")

### Student decisions (recorded as student contribution)

- **D-030:** a proof that crashes on the original humanize too is relabelled from `broken_test` to "fails on original" and noted separately as a possible pre-existing bug, a different type of bug from the planted ones.
- Push and continue with the v2 runs.

### What Claude did

- Pushed 069dac8.
- **D-030 in the grader.** The pytest plugin records where each crash was raised.
  - Raised inside the library's `src/` on the original, with the same exception as on the buggy code → `fails_on_original` + `possible_preexisting`. Otherwise → `broken_test`.
  - The labels are script-only; credit and precision are unchanged, as pre-registered.
  - Metrics gained `possible_preexisting` and `possible_preexisting_ids`. A new fixture (PREEXIST) covers it, alongside the existing TYPO fixture; 80 self-tests pass.
  - The v1 run was re-labelled into a new file, `grade.relabel-D030.json`, with `grade.json` unchanged (append-only). The verdicts are identical, and T-004 is now `fails_on_original`.
- **Ran v2 ×3 on `humanize-dev`** (iteration 1 result):
  - Recall 1.0 in all 3 runs (v1: 0.667).
  - Precision mean 0.69 (0.33–1.0). One run proved 5 real pre-existing `inf` crashes, plus one assertion-type false positive that is also plausibly pre-existing.
  - About $1.48 per run, 0 schema errors.
  - Verdict: v2 kept.
- Updated spec 03, DECISIONS (D-030), ITERATIONS, STATUS. Committed and pushed.

### Claude's response (summary)

- Reported the v2 results, and asked whether the site should also show a second precision figure that excludes possible pre-existing bugs. Next up: the single-agent baseline.

---

## Entry 021 — 2026-11-29 — Phase: 3 Harness

### Student prompt (verbatim)

> Have the site show precisions without possible pre-existing bugs. What's next?

### Student decisions (recorded as student contribution)

- **D-031:** the site shows two precision figures: the official, pre-registered one, and a secondary one that leaves out possible pre-existing bugs.

### What Claude did

- Added `precision_excl_preexisting` to the grader's metrics (same true positives; possible pre-existing findings removed from the denominator). The official `precision` is unchanged. One new assertion in the fixture test; 80 self-tests pass.
- Did not regrade old runs (append-only); the site can compute the same figure from fields already in their `grade.json`.
- Updated spec 03, spec 05, DECISIONS (D-031), STATUS. Committed.

### Claude's response (summary)

- Explained what comes next: the single-agent baseline (one agent, same model, tools and sandbox, budget equal to the multi-agent mean), its dev-fixture check, then the official runs and ablations.

---

## Entry 022 — 2026-11-29 — Phase: 3 Harness

### Student prompt (verbatim)

> Push and build it

### Student decisions (recorded as student contribution)

- Push cf70f2e, then build the single-agent baseline.

### What Claude did

- Pushed cf70f2e.
- **Built the single-agent baseline (D-032):** `harness/single.py`, prompt `agents/single.v1.md`, schema `agents/schemas/bugs.json`.
  - One agent does the whole task with the same model, effort, tools, sandbox, compaction and leak check as the team.
  - One task-wide spending cap equal to the mean cost of the complete multi-agent runs on the same benchmark; a schema-repair call only gets what is left.
  - The same code pre-check of proofs; no skeptic, no retry loop. Partly written output is salvaged entry by entry.
  - The prompt carries the same guidance as the team's prompts (contracts from written text, the four bug kinds, proof rules) and nothing about the fixture.
  - 5 offline tests; 85 self-tests pass. The orchestrator now records only its own role prompts in `config.json`.
- **Live dev check** `runs/single-v1-humanize-dev-20261129-130012`: budget $1.46 (mean of the 3 v2 runs). Found and proved all 3 dev bugs, precision 1.0, 0 false positives. It spent $0.22 in 66 s (13 turns, 1 guard denial), then stopped; it read 4 of the 5 modules and never opened `i18n.py`.
- Updated DECISIONS (D-032), spec 04, STATUS. Committed and pushed.

### Claude's response (summary)

- Reported that the baseline matches the team on the dev fixture at about a seventh of the cost, so the 3-bug fixture can't separate the systems; the official benchmark will. Asked whether the baseline prompt should require it to examine every listed module before stopping (the team covers every module by construction).

---

## Entry 023 — 2026-11-29 — Phase: 3 Harness

### Student prompt (verbatim)

> Yes, require coverage

### Student decisions (recorded as student contribution)

- **D-033:** the single-agent baseline prompt must require examining every listed module before stopping.

### What Claude did

- Wrote `agents/single.v2.md`: v1 plus a Coverage section (examine every listed module and public function, keep a module checklist in NOTES.md, finding bugs early is not a reason to stop); the final line now reports modules examined / listed. Nothing about how many bugs exist. `single.py` defaults to v2; the prompt test covers v1 and v2; 85 self-tests pass.
- Recorded D-033. Committed (5c58f9c).
- **Dev check** `runs/single-v2-humanize-dev-20261129-130451`: the tool log shows it read all 5 modules (v1 skipped `i18n.py`). Found and proved all 3 dev bugs, precision 1.0, $0.22, 79 s, 12 tool calls (1 harmless `/tmp` denial). Final line `DONE 3 5/5`. It wrote the checklist but did not tick modules off.
- Updated STATUS. Committed.

### Claude's response (summary)

- Reported that coverage now happens. Asked to push and start the official runs.

---

## Entry 024 — 2026-11-29 — Phase: 3 → 6 Official runs

### Student prompt (verbatim)

> Push and start runs

### Student decisions (recorded as student contribution)

- Push, then start the official runs.

### What Claude did

- Pushed. Ran 3 official team runs (multi-v2) on the sealed tier-1 benchmark `humanize-4.17.0-t1-s20261129` (20 bugs), each graded by script:
  - recall 0.70, 0.65, 0.40 (mean 0.58); precision 0.93, 1.0, 1.0; 0 false positives; 1 invalid proof; cost $1.87, $2.47, $1.74 (mean $2.03); 40–49 agent calls, 5–8 min each.
- Meanwhile built the ablations (D-034): `--generalist` (one hunter per shard, same total allowance), `--no-prover` (triaged claims, no proofs), and `harness/grade_claims.py` (script-only location scoring of claims). 87 self-tests.
- Fixed run provenance: other runs' files in `runs/` no longer mark the code "+dirty" (explains the +dirty on earlier dev runs). An ablation commit swept in a partial snapshot of official run 1 (completed later, nothing overwritten).
- The usage limit was reached before the single-agent and ablation runs. Updated STATUS. Committed and pushed.

### Claude's response (summary)

- Reported the official team results and that the single-agent runs and ablations are next.

---

## Entry 025 — 2026-11-29 — Phase: 6 Baseline and ablations

### Student prompt (verbatim)

> Usage is back. Continue.

### Student decisions (recorded as student contribution)

- Continue the official runs.

### What Claude did

- Ran 3 single-agent runs (budget auto-set to the team mean, $2.02) and 3 runs each of the no-skeptic, generalist and no-prover ablations on `humanize-4.17.0-t1-s20261129`; all graded by script (no-prover also by `grade_claims.py`).
- Wrote `harness/compare.py` (mean and range per system, script only), saved `results/compare-humanize-4.17.0-t1-s20261129.json`, and wrote `specs/RESULTS.md`.
- Checked the single agent's tool log for leaks: none; it read `src/`, `docs/`, `README.md` and ran the docstring examples.
- Results: single 0.60 recall / $0.23 vs team 0.58 / $2.02; no-skeptic 0.67 recall, 0.90 precision; generalist 0.70 recall; no-prover 0 false alarms by location. The pre-set "too easy" rule is not met.
- Updated STATUS. Committed (not pushed).

### Claude's response (summary)

- Reported that on tier 1 the multi-agent design shows no advantage over one agent, and proposed running both on the sealed historical benchmark (tier 3) before building the site.

---

## Entry 026 — 2026-11-29 — Phase: 6 Baseline and ablations

### Student prompt (verbatim)

> Push and run tier 3

### Student decisions (recorded as student contribution)

- Push the tier-1 results, then run team and single ×3 on the historical benchmark (tier 3).

### What Claude did

- Pushed f0b24ec. Ran 3 team runs, then 3 single-agent runs (cap = team mean, $1.53) on `humanize-4.17.0-hist`; all graded by script.
- Results: team recall 0.17 (0.125–0.25) vs single 0.125 (0–0.25); team 0 false positives, single 1 in 3 runs; team official precision 0.61, lowered by 3 possible pre-existing bugs (1.0 excluding them) vs single 0.83; cost $1.53 vs $0.49.
- Saved `results/compare-humanize-4.17.0-hist.json`, added the tier-3 section to `specs/RESULTS.md`, updated STATUS. Committed and pushed.

### Claude's response (summary)

- Reported that both systems mostly fail on real historical bugs, with the team slightly ahead but within noise, and that the React site is next.

---

## Entry 027 — 2026-11-29 — Phase: 7 Site

### Student prompt (verbatim)

> Build the site

### Student decisions (recorded as student contribution)

- Build the React site.

### What Claude did

- Wrote `harness/build_site_data.py`: generates `site/public/data/*.json` from runs/, benchmark summaries and seal, agents/, PROMPT_LOG.md, DECISIONS.md, ITERATIONS.md and a fresh pytest run (87/87). Added proven / true-positive counts to `harness/compare.py`.
- Built the site in `site/` (React 18 + Vite 5 + TypeScript + Recharts, pinned): Home, The Problem, Why Multi-Agent, How It Works (clickable pipeline with every prompt version and schema), Benchmark (seal commit before first run), Findings (all 276 findings with test code and grader checks, plus an animated story of one bug), Results (both precision figures, D-031), Iterations, Validation, Critiques, Timeline (verbatim prompts, student decisions highlighted, decision log), Tokens.
- Checked every page in the browser preview: no console errors, charts render, works at phone width with no sideways scroll, light and dark mode. Fixed overlapping chart labels.
- Added the GitHub Pages workflow (`.github/workflows/pages.yml`) and a preview config (`.claude/launch.json`). Recorded D-035. Updated STATUS. Committed (not pushed).

### Claude's response (summary)

- Summarized the site, and explained that pushing deploys it once Pages is enabled in the repository settings (Source: GitHub Actions).

---

## Entry 028 — 2026-11-29 — Phase: 7 Site

### Student prompt (verbatim)

> (pasted the suggested `/compact ...` line as a message; it arrived as text, so no compaction ran)

### What Claude did

- Nothing to change. Explained that the line has to be entered as a command to compact, and that the push of 06af149 is still waiting for the student's OK.

---

## Entry 029 — 2026-11-29 — Phase: 7 Site

### Student prompt (verbatim)

> push it. Source has been turned to github actions as well.

### Student decisions (recorded as student contribution)

- Approved pushing the site to GitHub; enabled GitHub Pages with Source: GitHub Actions.

### What Claude did

- Logged this entry, committed, and pushed main (site, data and Pages workflow) to origin. Checked the Pages workflow run and the live site.

### Claude's response (summary)

- Reported the push, the workflow result and the live site URL.

---

## Entry 030 — 2026-11-29 — Phase: 7 Reveal

### Student prompt (verbatim)

> Do the reveal

### Student decisions (recorded as student contribution)

- Reveal the answer key now that all official runs are done.

### What Claude did

- Ran `benchmark/seal.py --verify` on the working copy: all 9 hashes match.
- Removed the reveal entries from `.gitignore` and committed `benchmark/sealed/`, `benchmark/build/` and `runs/_checks/oracle-*` (afb0e6f). Cloned the repository fresh and ran `seal.py --verify` there: passed, so the committed bytes match `SEAL.txt` from 9a6aa8a (committed before the first agent run).
- Extended `harness/build_site_data.py` to add the reveal commit, a fresh seal check and each benchmark's answer key with per-system counts of runs that proved each bug. Added the answer-key table and reveal note to the Benchmark page; updated the Validation page note. Checked it in the browser preview (no console errors, no sideways scroll at phone width).
- Recorded D-036; added the per-bug results to `specs/RESULTS.md`, the reveal note to spec 02, and updated STATUS. Committed and pushed.

### Claude's response (summary)

- Reported the verified reveal and the per-bug picture: tier 1 has 2 bugs nobody found and 5 found only by a team variant (none only by the single agent); tier 3 has 4 historical bugs nobody found.

---

## Entry 031 — 2026-11-30 — Phase: 7 Reveal

### Student prompt (verbatim)

> Push it

### Student decisions (recorded as student contribution)

- Approved pushing the reveal (afb0e6f, 8364ccd) to GitHub.

### What Claude did

- Logged this entry, committed and pushed main. Checked the Pages deploy and the live Benchmark page.

### Claude's response (summary)

- Reported that the reveal is public and the live site shows the answer key.

---

## Entry 032 — 2026-11-30 — Phase: 8 Summative evaluation

### Student prompt (verbatim)

> What's the final polish? Let's do it now. I will come back after reviewing the site and also email my teacher about the project to see if she's alright with it. It seems this is a good lesson that multi agent stuff is mostly unjustified, and the work has to genuinely 100% parallel, like each agent splitting off to do reasearch and do entirely different searches. If many are looking at the same thing in this case, it didn't do much better than just 1.

### Student decisions (recorded as student contribution)

- Do the summative evaluation polish now.
- The student's conclusion: multi-agent work pays off only when the agents' work is genuinely separate (different searches or pieces); many agents looking at the same thing did little better than one. Quoted verbatim on the Conclusions page.

### What Claude did

- Checked the specs for what the summative phase still owed: a success-criteria check, the iteration stop record, development tokens (promised in spec 04, missing on the site) and the README (still said "design phase").
- Tested the student's conclusion by script: `harness/overlap.py` scores every hunter's raw candidates against the revealed key. Tier 1: specialist hunters produced 56 candidates per run, 67% duplicates, each located bug named by 3.3 hunters; 2 generalists produced 19 candidates, 8% duplicates, and located about as many bugs (16.3 vs 16.7 of 20). The team located ~80% of bugs but proved 58%, so proving, not finding, was the bottleneck.
- Wrote `harness/dev_tokens.py`: development-session tokens from the Claude Code transcript (438 calls, 456k output tokens, 68.8M cached tokens re-read, 5 manual compactions), numbers only.
- Wrote `specs/SUMMATIVE.md` (criteria scorecard, the four reasons, overlap, lessons with the student's words, limitations, next steps). Found that clean-control runs were never made; marked that criterion "not measured" rather than running agents unasked.
- Site: new Conclusions page; development tokens on the Tokens page; a "What we learned" section on Home; two new critiques; a sentence on overlap in Why Multi-Agent. Checked in the browser preview (no console errors, no sideways scroll at phone width).
- Added 3 self-tests (90 total), recorded D-037 and D-038, the stop note in ITERATIONS, updated spec 04, spec 05, README and STATUS. Committed (not pushed).

### Claude's response (summary)

- Explained the polish, agreed with the conclusion and showed the overlap numbers that support it, with one caveat: context isolation was not tested, so the result covers a small library one agent can read whole. Asked about pushing and about running the clean controls.

---

## Entry 033 — 2026-11-30 — Phase: 8 Summative evaluation

### Student prompt (verbatim)

> LEt's do the clean control run. No reason not to then you can do the summative eval.

### Student decisions (recorded as student contribution)

- Run the clean controls (spec 02, Source 3), then finish the summative evaluation with the result.

### What Claude did

- Wrote `benchmark/control.py`: the unmodified humanize 4.17.0 in exactly the buggy workspaces' layout (a self-test checks the source is byte-identical and the file list matches). Committed it before running.
- Ran the team (`multi-v2`) 3 times on `humanize-4.17.0-control`, graded by script. Proven alarms per run: 0, 5, 0. Suspicions raised: 1, 6, 4. Cost $1.26–$1.55 per run, $4.21 in total.
- Read the 5 alarm proofs: one root cause. On the original library, `ordinal`, `apnumber`, `fractional`, `scientific` and `intword` raise OverflowError for `10**400` although their docstrings promise a string. humanize fixed the same crash in `intcomma` before 4.17.0 (#392, our HIST-007).
- Spec 03 says a person reviews control alarms. Recorded the evidence and Claude's recommendation (`real_upstream_bug`) in `results/control_review.json`, with the decision left to the student; the site reads it from there.
- Added `control_alarms` to `compare.py`; site: a clean-control section on Conclusions (criteria row now data-driven, "awaiting review"), a rewritten critique, the "Clean control" label. Updated SUMMATIVE, RESULTS, spec 02, D-039, STATUS. 92 self-tests pass. Committed (not pushed).

### Claude's response (summary)

- Reported the control result and asked the student to classify the 5 alarms, and whether to push.

---

## Entry 034 — 2026-11-30 — Phase: 8 Summative evaluation

### Student prompt (verbatim)

> Real upstream bug

### Student decisions (recorded as student contribution)

- Hand review of the 5 clean-control alarms (spec 03): **real upstream bug**. The huge-integer OverflowError in `ordinal`, `apnumber`, `fractional`, `scientific` and `intword` is a bug already in humanize 4.17.0, not a false alarm.

### What Claude did

- Recorded the decision in `results/control_review.json`, regenerated the site data (the Conclusions page reads the decision: clean-control criterion now met, 3 of 5 criteria met) and updated SUMMATIVE, RESULTS and STATUS. Committed (not pushed).

### Claude's response (summary)

- Confirmed the final scorecard and asked whether to push.

---

## Entry 035 — 2026-11-30 — Phase: 8 Summative evaluation

### Student prompt (verbatim)

> Push it

### Student decisions (recorded as student contribution)

- Approved pushing the summative evaluation, clean controls and control review to GitHub.

### What Claude did

- Logged this entry, committed and pushed main. Checked the Pages deploy and the live Conclusions page.

### Claude's response (summary)

- Reported that the live site shows the final results.

---

## Entry 036 — 2026-11-30 — Phase: 8 Summative evaluation

### Student prompt (verbatim)

> (pasted the suggested `/compact ...` line as a message; it arrived as text, so no compaction ran)

### What Claude did

- Nothing to change. Explained that the line must be entered as the `/compact` command itself to compact, and gave the updated line (next entry 037).

---

## Entry 037 — 2026-12-02 — Phase: 8 Summative evaluation (presentation)

### Student prompt (verbatim)

> Alright. We've completed everything. Lets make a pptx to present. Think back to the core requirements of this and maybe some different things we could have tried. This was the initial assignment. If what we did doesn't accomplish this then we can do a good bit more tonight if need be. The project is rather vague, and if anything what we did was very interesting. This class is experimental and things are crazy strict. I think we pass the bar on this one. Project 3 Description:vThis is the second option for project 3.  You will need to do something with a multi-agent pipeline.  
>
> DESIGN: Identify a problem for which a multi-agent system is a good solution.  Describe the problem and the reasons for selecting a multi-agent approach vs a single-agent approach. 
>
> IMPLEMENT: Create your multi-agent system.  Describe the agents and their roles.  Describe your process for specifying these agents.  
>
> TEST AND EVALUATE:  Run your multi-agent system and describe the outcome.  Examine your results and identify weaknesses in this system.  Describe what they are. 
>
> REFINE:  Address these weaknesses through changes in multi-agent specified behaviors.  Run the multi-agent system again and characterize how your changes impacted the performance of the system.  
>
> ITERATE: Repeat evaluation and refinement steps- describing as you make changes- until you are satisfied with system performance.
>
> SUMMATIVE EVALUATION: Identify places where an external reviewer may be critical of your choices or of multi-agent system behavior.  Describe how you would respond to those critiques.

### Student decisions (recorded as student contribution)

- Make a PowerPoint deck to present the project, checked against the assignment's six steps, including things we could have tried differently.
- Open to more work tonight if the project falls short of the assignment.

### What Claude did

- Built `presentation/Proof-Backed-Bug-Hunt.pptx` (19 slides, speaker notes on every slide) from a script, `presentation/build_deck.js` (pptxgenjs 3.12.0). Every number is copied from committed results (RESULTS, ITERATIONS, SUMMATIVE, results/*.json). Each slide carries a chip naming the assignment step it covers: DESIGN, IMPLEMENT, TEST & EVALUATE, REFINE, ITERATE, SUMMATIVE EVALUATION.
- Added a "What we could have tried instead" slide and the critique "You only iterated once" with its answer.
- Checked the deck with the pptx skill's validator (passed) and rendered every slide to images to fix layout (an evaluation renderer; its watermark is only in the check images, not the deck).
- Totalled agent spend from the run folders: 30 runs, $37.63.
- Checked the work against the assignment. All six steps are covered; the thinnest is ITERATE: one refinement cycle (v1 → v2) on the 3-bug dev fixture, then the planned variants on the sealed benchmark.

### Claude's response (summary)

- Delivered the deck, gave the step-by-step assessment, and recommended an optional second refinement cycle (v3) tonight, evaluated on a freshly sealed benchmark, to strengthen ITERATE. Committed (not pushed).

---

## Entry 038 — 2026-12-02 — Phase: 5/8 Iterate (iteration 2) and summative update

### Student prompt (verbatim)

> Yes, run v3

### Student decisions (recorded as student contribution)

- Run a second refinement cycle (v3) tonight on a freshly sealed benchmark, as Claude proposed.

### What Claude did

- Designed v3 from the official-run evidence (D-040): v2 prompts, one generalist hunter per shard, and a second, independent prover for every candidate left unproven or rejected (`orchestrate.py --v3`). Self-test added.
- Built a fresh tier-1 benchmark `humanize-4.17.0-t1-s20261202` (20 bugs, seed = build date by the D-022 rule), sealed it, and committed the pre-registration (change, prediction, keep/revert rule) before any run (0b2db52). Its key and build were git-ignored until the reveal.
- Ran 3 × `multi-v2`, 3 × `multi-v3`, then 3 × `single-v2` (budget = v2 mean, D-032), all graded by script. $11.80 in total.
- Result: recall v2 0.733, v3 0.717, single 0.683; precision 0.96 / 0.98 / 0.93; cost $2.26 / $1.47 / $0.21. Duplicates 72% vs 4%; both teams located 17 of 20 bugs. The second prover ran for 2 suspects in 3 runs and proved neither. By the pre-registered rule, v3 is **reverted** (no recall gain), though 35% cheaper. Tuning stopped.
- Revealed the new key with the runs (8e23514); the seal verifies for all four benchmarks.
- **Found and disclosed a bug (D-041):** the team's default hunter list included the generalist added for the ablation, so most v2 runs had 4 specialists + 1 generalist per shard. Run records were always correct; fixed the default (explicit list + self-test) and corrected the wording in specs, site and deck. Not re-run (no conclusion changes; about $35).
- Updated ITERATIONS (iteration 2 result, stop), RESULTS, SUMMATIVE (§1, §2, new §3b, lessons, limitations), specs 01/02/04, DECISIONS (D-040, D-041), STATUS; site: Conclusions iteration-2 section, "Tier 1, fresh seed" label, v3 colour, new critique, How It Works note; refreshed dev tokens; 95 self-tests pass; site builds.
- Deck: 20 slides now. Rewrote the ITERATE slide (two cycles: kept, reverted), added an iteration-2 results slide, and updated the totals (39 runs, $49.43), scorecard, specialization row, critique and "what we could have tried".

### Claude's response (summary)

- Reported the iteration-2 result, the D-041 disclosure, and asked whether to push.

---

## Entry 039 — 2026-12-02 — Phase: 5 Iterate (iteration 2)

### Student prompt (verbatim)

> Are they still running my computer shut off.

### What Claude did

- Checked the run folders and processes: all six team runs were still running (one finished). Explained that a real shutdown would kill local runs, which would then be kept and marked invalid, and asked the student to keep the computer awake for about 20 minutes.

### Claude's response (summary)

- Yes, still running; keep the computer awake until the single-agent runs finish.

---

## Entry 040 — 2026-12-02 — Phase: 8 Summative evaluation

### Student prompt (verbatim)

> Push it

### Student decisions (recorded as student contribution)

- Approved pushing the deck, iteration 2 (pre-registration, runs, reveal, write-up) and the D-041 fix to GitHub.

### What Claude did

- Logged this entry, committed and pushed main. Checked the Pages deploy and the live site.

### Claude's response (summary)

- Reported the push and the live site state.

---

## Entry 041 — 2026-12-02 — Phase: 8 Summative evaluation (presentation)

### Student prompts (verbatim)

> Why can't I download and open the deck normally as a pptx? Is my computer missing the technology?

> Lets just use a pdf.

### Student decisions (recorded as student contribution)

- Present from a PDF. Approved installing LibreOffice (winget) to export it.

### What Claude did

- Found that no program on the machine opens `.pptx` (no file association; no PowerPoint or LibreOffice). The file itself is valid.
- Installed LibreOffice 26.8.3 with winget and exported `presentation/Proof-Backed-Bug-Hunt.pdf` (20 pages) from the deck; checked every page as an image. Speaker notes are not in the PDF; they stay in the `.pptx`.

### Claude's response (summary)

- Explained the cause, delivered the PDF, and asked whether to push it.

---

## Entry 042 — 2026-12-02 — Phase: 8 Summative evaluation (presentation)

### Student prompt (verbatim)

> Push it

### Student decisions (recorded as student contribution)

- Approved pushing the presentation PDF to GitHub.

### What Claude did

- Logged this entry, committed and pushed main.

### Claude's response (summary)

- Confirmed the push and where the PDF is on GitHub.

---

## Entry 043 — 2026-12-07 — Phase: 8 Summative evaluation (presentation)

### Student prompt (verbatim)

> I have to present that slide tomorrow. We aren't expected to make it some big grand thing. 5 minutes is enough. I also need to practice and would like there to be a good bit of simple quick explanations of things on the slides as well. Help me out here.

### Student decisions (recorded as student contribution)

- The talk is 5 minutes, not a full walk-through. Slides should carry short, simple explanations, and the student needs material to practise from.

### What Claude did

- Added a 7-slide, 5-minute deck, `presentation/Proof-Backed-Bug-Hunt-5min.pptx` and `.pdf`, built by `presentation/build_short.js`. It uses the same theme and committed numbers as the full deck. Every slide has an "In plain words" box (what an agent is, what a test proves, recall and precision, the detective-squad and same-room comparisons). Slides: title, the idea, team vs one agent, fair test, results, why and what changed (refine kept, iterate reverted), lessons.
- Wrote `presentation/SCRIPT-5min.md`: a timed script (about 4½ minutes), one key line per slide for practising without the script, and one-line answers to likely questions. The script is also in each slide's speaker notes.
- Validated the pptx, exported the PDF with LibreOffice and checked every page as an image. The 20-slide deck is unchanged and stays as the backup and the full record.
- Recorded D-042.

### Claude's response (summary)

- Delivered the short deck, PDF and practice script, with tips for rehearsing.

---

## Entry 044 — 2026-12-07 — Phase: 8 Summative evaluation (presentation)

### Student prompt (verbatim)

> Push it

### Student decisions (recorded as student contribution)

- Approved pushing the 5-minute deck, PDF and practice script to GitHub.

### What Claude did

- Logged this entry, committed and pushed main.

### Claude's response (summary)

- Confirmed the push and where the short deck and script are on GitHub.

---

## Entry 045 — 2026-12-07 — Phase: 8 Summative evaluation (presentation)

### Student prompt (verbatim)

> I also need to walk through the actual site of course, so add notes on the slides for where to show it on the site, if you didn't already do that.

### Student decisions (recorded as student contribution)

- The talk includes a walk-through of the live site, tied to the slides.

### What Claude did

- Added an "ON THE SITE → page" tag to the top right of every slide in the 5-minute deck (Home, Findings, How It Works, Benchmark, Results, Conclusions, Conclusions), and put a "SITE" direction at the top of each slide's speaker notes saying what to point at (for example, "The story of one bug" on Findings, the seal time on Benchmark).
- Updated `presentation/SCRIPT-5min.md`: open the site pages as browser tabs beforehand, a site step under each slide with its time, and which two visits are optional. With the visits the talk runs just under 6 minutes, or about 5½ without the optional ones.
- Rebuilt, validated and re-exported the PDF; checked the pages.

### Claude's response (summary)

- Explained the site cues, the tab set-up and the timing.

---

## Entry 046 — 2026-12-07 — Phase: 8 Summative evaluation (presentation)

### Student prompt (verbatim)

> Push it

### Student decisions (recorded as student contribution)

- Approved pushing the 5-minute deck with site cues and the updated script.

### What Claude did

- Logged this entry, committed and pushed main.

### Claude's response (summary)

- Confirmed the push.

---

## Entry 047 — 2026-12-08 — Phase: 8 Summative evaluation

### Student prompt (verbatim)

> Alright. Do you think that one generalist that slipped in caused the overlap seen with the specialists or no?

### What Claude did

- Recomputed the overlap for every official `multi-v2` run on both tier-1 benchmarks (s20261129 and s20261202), once with all hunters and once with the stray generalist's candidates removed. It used the same location rule and triage merge groups as `harness/overlap.py`, in a scratch script; nothing in `results/` was changed.
- Result: the one tier-1 run without the generalist had 58% duplicates and 2.6 hunters per located bug. With the generalist removed, the other five runs had 64–66% duplicates and 2.8–2.9 hunters per located bug (70–73% and 3.5–3.9 with it). The specialists located the same number of bugs, give or take one, without it.

### Claude's response (summary)

- No: the generalist adds about 6–8 points of duplication, but the four specialists overlap heavily on their own (58–66%), against 8% for two generalists on separate halves. Hunters run in parallel without seeing each other, so removing the generalist's candidates is a fair stand-in for a run without it. Offered to add this check to `harness/overlap.py` and the write-up.

---

## Entry 048 — 2026-12-08 — Phase: 8 Summative evaluation

### Student prompt (verbatim)

> Yes, add it

### Student decisions (recorded as student contribution)

- Add the with-and-without-generalist overlap check (entry 047) to the scripts, results and write-up.

### What Claude did

- `harness/overlap.py`: for a specialist team run that also had a generalist (D-041), it now also reports `specialists_only` (the same measures without the generalist's candidates, reusing the triager's merge groups), plus `generalist_in_team` per run and `specialists_only_mean` per system. Earlier numbers are unchanged. Added a self-test; all 96 self-tests pass (79 harness, 17 benchmark).
- Regenerated `results/overlap.json` and the site data. On tier 1 the specialists alone made 62% duplicates (2.8 hunters per located bug), and 65% (2.9) on the fresh set. The one run without a generalist had 58%. Two generalists made 8%.
- `specs/SUMMATIVE.md` §3 and limitations, D-043 in `specs/DECISIONS.md`, and a "Was it the stray generalist?" paragraph on the site's Conclusions page. Checked the page in a local preview.

### Claude's response (summary)

- Summarised the change and the numbers; nothing pushed.

---

## Entry 049 — 2026-12-08 — Phase: 8 Summative evaluation

### Student prompt (verbatim)

> Push it

### Student decisions (recorded as student contribution)

- Approved pushing the D-043 overlap check (script, results, write-up, site).

### What Claude did

- Logged this entry, committed, pushed main, and checked that the site deploy ran.

### Claude's response (summary)

- Confirmed the push and the live site update.
