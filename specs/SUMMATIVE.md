# Summative evaluation

Written 2026-11-30, after all official runs and the reveal. Every number here is produced by a script from committed data: `harness/compare.py` (results), `harness/overlap.py` (hunter overlap, D-037) and `harness/dev_tokens.py` (development tokens, D-038). The site's **Conclusions** page shows the same results.

## 1. Success criteria (from `00-overview.md`) against what we measured

| Criterion | Target | Measured (tier 1, 20 injected bugs, mean of 3 runs) | Met? |
|---|---|---|---|
| Precision | ≥ 0.9 | Team 0.98; single 0.95; generalist 0.98; no-skeptic 0.90 | **Yes** |
| Recall on injected bugs | ≥ 0.6 | Team 0.58 (runs 0.40–0.70); single 0.60; generalist 0.70 | **No for the team** (just under, within its own spread); yes for single and generalist. On iteration 2's fresh benchmark the team reached 0.73 (v2) and 0.72 (v3), but the criterion was set on the official tier 1, so the verdict stands |
| Recall on historical bugs | reported separately | Team 0.17, single 0.125 (8 bugs) | Reported |
| Clean controls | ≤ 1 false alarm per clean run | 3 team runs on the unmodified library (D-039): **0, 5, 0** proven alarms. The 5 are one root cause: huge integers make `ordinal`, `apnumber`, `fractional`, `scientific` and `intword` raise OverflowError although their docstrings promise a string. The hunters raised 1, 6 and 4 suspicions | **Yes.** The student reviewed the 5 alarms as a **real upstream bug** (PROMPT_LOG 034), so there were 0 false alarms per clean run |
| Beats the single-agent baseline | more proven bugs at a comparable budget, or explain why not | Tie on recall (0.58 vs 0.60) at about 8.7× the cost. Fresh benchmark (iteration 2): 0.73 vs 0.68 at about 11×, within the spread | **No, explained in §3** |
| Every number reproducible | from committed data and scripts | The seal verifies from a fresh clone; the grader, comparison and site-data scripts run offline; 90 self-tests | **Yes** |

The iteration stop rule (spec 04) also needs recording. **Iteration 1 (prompts v2) was kept**; the dev fixture was then saturated (recall 1.0 in 3 of 3 v2 runs), and tuning on the official benchmarks was not allowed. **Iteration 2 (`multi-v3`, D-040, added 2026-12-02)** targeted the weaknesses the official runs exposed and was tested on a fresh sealed benchmark; it was **reverted** by its pre-registered rule (no recall gain), though it cut cost 35% (§3b). Tuning then stopped. The "too easy" rule (v1 recall ≥ 0.9 and single ≥ 0.8) was not triggered, so the official tier stayed at tier 1. Tier 3 was then run as planned.

### Clean controls in detail (added 2026-11-30)

- Workspace: `benchmark/build/humanize-4.17.0-control/work`, the vendored library unmodified, laid out exactly like the buggy workspaces (`benchmark/control.py`; a self-test checks the source is byte-identical).
- The pipeline cannot know it is a control: same prompts, same budget, same system (`multi-v2`).
- Run `-094626`: 1 suspicion, unproven. Run `-094632`: 4 suspicions, all unproven. Run `-094629`: 6 suspicions, 5 proven; the grader marks each `CONTROL_ALARM` because it fails on the clean code. Mean cost $1.40, 4.0 min.
- The 11 suspicions in total are what the no-prover ablation would have reported as bugs on bug-free code. The proof stage stopped 6 of them; the 5 that got through are proven crashes.
- Evidence for the review is in `results/control_review.json`. Claude recommends `real_upstream_bug`: one root cause (`float(value)` raising OverflowError outside the caught exceptions), docstrings that promise the input is handled, and humanize's own earlier fix of the same crash in `intcomma` (#392, our HIST-007). The student's decision (PROMPT_LOG 034): **real upstream bug**.

## 2. The four reasons for multi-agent, tested

| Reason (lecture concept) | Test | Verdict |
|---|---|---|
| Parallel, independent work (concurrent fan-out) | Wall-clock time and recall vs single | **Not supported.** Single 1.5 min vs team 6.6 min per run, same recall |
| Context isolation (context protection) | Recall as the codebase grows | **Not tested at scale.** humanize (~1.7k lines) fits in one context; the single agent needed no compaction |
| Specialization (prompts and tools) | Generalist vs specialist hunters | **Not supported, twice.** Tier 1: 2 generalist hunters reached recall 0.70 at $1.52; the 8–10-hunter team 0.58 at $2.02. Fresh benchmark: removing the 4 specialists per shard (v3) kept recall (0.72 vs 0.73) and cut cost 35% |
| Maker-checker (separate skeptic) | With vs without the skeptic | **A trade-off.** Precision 0.98 → 0.90 without it, recall 0.58 → 0.67 |

The proof requirement, the part that is not multi-agent, was the part that worked: 0 false positives for the team, and the single agent's own claims passed the same script check.

## 3. Why the team didn't beat one agent: the hunters looked at the same code

`harness/overlap.py` scores every hunter's raw candidates against the revealed answer key with the grader's location rule (file + function):

| Tier 1, mean of 3 runs | Specialists (team) | Generalists |
|---|---|---|
| Hunters that reported anything | 9.3 | 2 |
| Raw candidates | 56 | 19 |
| Share merged as a duplicate of another hunter's candidate | **67%** | 8% |
| Planted bugs whose location some hunter named (of 20) | 16.7 | 16.3 |
| Distinct hunters naming each located bug | **3.3** | 1.0 |
| Located bugs named by only one hunter | 1.7 | 16.3 |

- The specialist hunters split the library into shards, but four specialists (and, in 2 of 3 runs, a generalist too, D-041) read each shard. They mostly found the same obvious bugs: two thirds of their output was repeats.
- Two generalists, each on a different half of the code, located just as many bugs with almost no overlap, for less money.
- **The stray generalist did not cause the overlap (D-043).** `harness/overlap.py` also measures the specialists alone, leaving out the generalist's candidates (hunters run in parallel and never see each other's output). The one tier-1 run without a generalist had 58% duplicates and 2.6 hunters per located bug. Across all six team runs on both 20-bug sets, the specialists alone made 58–66% duplicates (tier-1 mean 62%, 2.8 hunters per bug; fresh set 65%, 2.9), against 8% for two generalists. The generalist added about 6–8 points.
- The team pointed at the right function for about 80% of bugs (location recall 0.80) but proved only 58%. The loss is in triage and proving, not in finding. More hunters cannot fix that.

## 3b. Iteration 2 on a fresh benchmark (added 2026-12-02, D-040)

- **Change:** `multi-v3` = v2 prompts, one generalist hunter per shard instead of the specialists, and a second, independent prover for every candidate the first attempt left unproven or rejected. Pre-registered with a keep/revert rule before any run.
- **Test:** a new sealed tier-1 build, `humanize-4.17.0-t1-s20261202` (20 bugs nobody had seen), 3 runs each of v2, v3 and the single agent.
- **Result:** recall v2 0.733, v3 0.717, single 0.683; precision 0.96, 0.98, 0.93; cost $2.26, $1.47, $0.21. Duplicates among raw candidates: 72% (v2) vs 4% (v3); both teams' hunters named 17 of 20 bug locations.
- **Verdict: reverted** (recall not higher). The overlap finding replicated on fresh bugs, and removing the specialists saved a third of the cost. But the second prover was triggered only twice in 3 runs and proved neither: on this benchmark proving was not the bottleneck. We had generalised the bottleneck from one benchmark, and the new one showed the loss happens earlier, in finding and triage.

## 4. Lessons

**The student's conclusion** (PROMPT_LOG 032, verbatim):

> It seems this is a good lesson that multi agent stuff is mostly unjustified, and the work has to genuinely 100% parallel, like each agent splitting off to do reasearch and do entirely different searches. If many are looking at the same thing in this case, it didn't do much better than just 1.

The overlap numbers in §3 support this directly. Our additions:

- **Split the work, not the viewpoint.** Agents earn their cost when each one gets a different piece of the problem: a different shard, source or search. Several agents looking at the same code with different "personalities" mostly repeat each other.
- **The bottleneck decides, and it has to be measured, not assumed.** On tier 1, finding was easy and proving was hard, so adding finders added cost, not bugs. Iteration 2 moved budget to proving and found that on fresh bugs proving was no longer where bugs were lost.
- **Measure against one strong agent first.** With the same tools and the same script check, one agent was the baseline to beat, and it was hard to beat. The lecture's 3–10× cost warning held: we measured 8.7× on tier 1 and 3.1× on tier 3.
- **Where our result does not reach.** We could not test context isolation. A codebase too large for one context, or tasks that need many independent searches, are where the lecture says splitting is necessary. Our evidence is about a small library that one agent can read whole.

## 5. Limitations

- 3 runs per system. The team's tier-1 recall ranged 0.40–0.70, so smaller differences are not claimed.
- The team's hunter list was not what the spec described in most runs: 4 specialists + 1 generalist per shard (D-041). Every run records its real list, and the conclusions about overlap hold either way: the specialists alone overlapped 58–66% (D-043).
- One library, one model (Sonnet 5.5, medium effort), one prompt version per system.
- Clean controls were run for the team only, not the single agent; one of three control runs produced 5 alarms, which the student reviewed as a real upstream bug (§1).
- No-prover claims are scored by location, which is generous to that ablation.
- Development tokens cover only the main Claude Code conversation recorded in its transcript file; subagents and the harness's sign-in checks are excluded (D-038).

## 6. What we would do next

1. Run the single agent on the clean control, and report the huge-integer crash to humanize if the review confirms it.
2. Test context isolation for real: tier 4 (two libraries, ~5k lines) for team vs single.
3. Spend the multi-agent budget where the bottleneck is: several provers trying different tests for each located-but-unproven bug, instead of more hunters.
