# STATUS — read this first after a compact or a clear

**Last updated:** 2026-11-29
**Current phase:** 1 — Specs (drafted, awaiting student review)

## Done
- Project chosen: proof-backed bug hunt (D-005)
- Git and Python 3.13 installed; repo created and pushed (`origin/main`)
- Specs drafted: `00-overview`, `01-agents`, `02-benchmark`, `03-grading`, `04-experiment`, `05-site`, `DECISIONS`

## Next
1. Student reviews the specs (especially the agent roster and success criteria)
2. Decide **D-008, the runner** (Claude Code headless vs API). If A: install the Claude Code CLI and test one `claude -p` call with JSON output
3. Phase 2: survey candidate libraries → pick one (D-009) → write `benchmark/inject.py` → build and seal the benchmark
4. Phase 3: harness (orchestrator skeleton, grader and its fixture tests, token logging)

## Open questions
- D-008 runner backend
- D-009 target library
- Which model for each agent role (cost vs quality)
- How the runner supports earlier auto-compaction (verify in Phase 3)

## Phase checklist
- [x] 1 Specs drafted
- [ ] 1 Specs approved by student
- [ ] 2 Benchmark built and sealed
- [ ] 3 Harness and grader, with self-tests passing
- [ ] 4 Agents v1 and the first evaluated run
- [ ] 5 Iterations
- [ ] 6 Baseline and ablations
- [ ] 7 Site live on GitHub Pages
- [ ] 8 Summative evaluation
