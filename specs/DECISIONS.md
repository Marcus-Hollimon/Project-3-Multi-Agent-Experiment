# Decision Log

Format: ID · date · **who decided** · decision · options considered · reason.

| ID | Date | Decided by | Decision | Options considered | Reason |
|---|---|---|---|---|---|
| D-001 | 2026-11-29 | Student | Track prompts (verbatim) in `PROMPT_LOG.md` | — | Backup in case the instructor wants it (carried over from Project 2) |
| D-002 | 2026-11-29 | Student (on Claude's advice) | Track tokens after all | Don't track / track | Student first said no unless easy; Claude showed it is nearly free, and it is key evidence for "is multi-agent worth the cost" |
| D-003 | 2026-11-29 | Student | Prefer compacting over clearing; use state files so agents survive auto-compaction | Clear / compact | Student preference; keeps continuity |
| D-004 | 2026-11-29 | Student | Reject the social deduction game | Game, bug hunt, 19 other ideas | The course's reviewer is skeptical of AI code and testing. The project should address "how does a person know it works" |
| D-005 | 2026-11-29 | Student | **Project: Proof-backed bug hunt** | Bug hunt, test-the-tests auditor, hallucinated-dependency checker, requirements checker, accessibility auditor | Real problem (noisy AI reviewers); an answer key graded by machine; directly addresses the skeptical reviewer |
| D-006 | 2026-11-29 | Student | Deliverable: a GitHub Pages site showing everything, for a skeptical audience | — | Student requirement |
| D-007 | 2026-11-29 | Student (Claude proposed) | Target: real Python libraries; bugs from historical reverts, deterministic mutation, and clean controls; hidden answer key; proof = fails on buggy code and passes on original | Benchmarks like QuixBugs (likely memorized), own toy code, real libraries | Realistic, reproducible, no AI in the answer key |
| D-008 | 2026-11-29 | Student | **Runner: Claude Code headless** (`claude -p --output-format json`) | A: Claude Code headless (subscription) · B: Claude API (key with credits) | Uses the existing subscription, no separate billing; JSON output reports tokens and cost per call |
| D-009 | 2026-11-29 | Claude (student may veto) | **Primary library: `humanize` 4.17.0; secondary: `python-tabulate` 0.10.0** | humanize, python-slugify, tabulate, more-itertools, toolz, inflect (survey table in `02-benchmark.md`) | humanize is small enough to read whole (1.7k lines), MIT, full of documented thresholds (sizes, times, ordinals) that make natural boundary bugs, has 65 fix commits with tests for historical bugs, and its 732 tests run in under 3 s on Windows, so the mutant validity filter is cheap. tabulate is a different style of code (one big table-formatting module), good for the "not specific to one codebase" check |
| D-010 | 2026-11-29 | Student | Commit identity: GitHub noreply email | Noreply / Gmail | Keep personal email private on a public repo |
| D-011 | 2026-11-29 | Claude | Orchestrator is deterministic Python code, not an LLM | LLM lead agent / code | Reproducible, zero tokens for coordination, easier to audit; matches the lecture's "agents coordinated in code" |
| D-012 | 2026-11-29 | Claude | Agents never see the library's own tests | Show / hide | Otherwise hunters just run the tests and "find" every injected bug; it would measure nothing |
| D-013 | 2026-11-29 | Student (Claude picked the stack) | **Site: React + Vite + TypeScript, Recharts for charts, built and deployed by GitHub Actions.** Visual-first, digestible, cleanly separated sections | Plain HTML/JS (original spec), React + Vite, Next.js, Svelte | Student asked for a fun, intuitive site heavy on data visualization and free to use React. Vite builds to static files GitHub Pages can host; Recharts is the simplest React charting library; Next.js adds server features we don't need |
| D-014 | 2026-11-29 | Student | Phase 1 specs approved | — | Student read all specs and agreed ("Let's go do it") |
