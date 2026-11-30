# Summative evaluation

Written 2026-11-30, after all official runs and the reveal. Every number here is produced by a script from committed data: `harness/compare.py` (results), `harness/overlap.py` (hunter overlap, D-037) and `harness/dev_tokens.py` (development tokens, D-038). The site's **Conclusions** page shows the same results.

## 1. Success criteria (from `00-overview.md`) against what we measured

| Criterion | Target | Measured (tier 1, 20 injected bugs, mean of 3 runs) | Met? |
|---|---|---|---|
| Precision | ≥ 0.9 | Team 0.98; single 0.95; generalist 0.98; no-skeptic 0.90 | **Yes** |
| Recall on injected bugs | ≥ 0.6 | Team 0.58 (runs 0.40–0.70); single 0.60; generalist 0.70 | **No for the team** (just under, within its own spread); yes for single and generalist |
| Recall on historical bugs | reported separately | Team 0.17, single 0.125 (8 bugs) | Reported |
| Clean controls | ≤ 1 false alarm per clean run | 3 team runs on the unmodified library (D-039): **0, 5, 0** proven alarms. The 5 are one root cause: huge integers make `ordinal`, `apnumber`, `fractional`, `scientific` and `intword` raise OverflowError although their docstrings promise a string. The hunters raised 1, 6 and 4 suspicions | **Yes.** The student reviewed the 5 alarms as a **real upstream bug** (PROMPT_LOG 034), so there were 0 false alarms per clean run |
| Beats the single-agent baseline | more proven bugs at a comparable budget, or explain why not | Tie on recall (0.58 vs 0.60) at about 8.7× the cost | **No, explained in §3** |
| Every number reproducible | from committed data and scripts | The seal verifies from a fresh clone; the grader, comparison and site-data scripts run offline; 90 self-tests | **Yes** |

The iteration stop rule (spec 04) also needs recording: **one iteration (prompts v2) was kept, then tuning stopped**, because the dev fixture was saturated (recall 1.0 in 3 of 3 v2 runs). It could no longer show a gain, and tuning on the official benchmarks was not allowed. The "too easy" rule (v1 recall ≥ 0.9 and single ≥ 0.8) was not triggered, so the official tier stayed at tier 1. Tier 3 was then run as planned.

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
| Specialization (prompts and tools) | Generalist vs specialist hunters | **Not supported.** 2 generalist hunters: recall 0.70 at $1.52; 8–10 specialists: 0.58 at $2.03 |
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

- The specialist hunters split the library into shards, but four specialists read each shard. They mostly found the same obvious bugs: two thirds of their output was repeats.
- Two generalists, each on a different half of the code, located just as many bugs with almost no overlap, for less money.
- The team pointed at the right function for about 80% of bugs (location recall 0.80) but proved only 58%. The loss is in triage and proving, not in finding. More hunters cannot fix that.

## 4. Lessons

**The student's conclusion** (PROMPT_LOG 032, verbatim):

> It seems this is a good lesson that multi agent stuff is mostly unjustified, and the work has to genuinely 100% parallel, like each agent splitting off to do reasearch and do entirely different searches. If many are looking at the same thing in this case, it didn't do much better than just 1.

The overlap numbers in §3 support this directly. Our additions:

- **Split the work, not the viewpoint.** Agents earn their cost when each one gets a different piece of the problem: a different shard, source or search. Several agents looking at the same code with different "personalities" mostly repeat each other.
- **The bottleneck decides.** Here, finding was easy and proving was hard. Adding finders added cost, not bugs.
- **Measure against one strong agent first.** With the same tools and the same script check, one agent was the baseline to beat, and it was hard to beat. The lecture's 3–10× cost warning held: we measured 8.7× on tier 1 and 3.1× on tier 3.
- **Where our result does not reach.** We could not test context isolation. A codebase too large for one context, or tasks that need many independent searches, are where the lecture says splitting is necessary. Our evidence is about a small library that one agent can read whole.

## 5. Limitations

- 3 runs per system. The team's tier-1 recall ranged 0.40–0.70, so smaller differences are not claimed.
- One library, one model (Sonnet 5.5, medium effort), one prompt version per system.
- Clean controls were run for the team only, not the single agent; one of three control runs produced 5 alarms, which the student reviewed as a real upstream bug (§1).
- No-prover claims are scored by location, which is generous to that ablation.
- Development tokens cover only the main Claude Code conversation recorded in its transcript file; subagents and the harness's sign-in checks are excluded (D-038).

## 6. What we would do next

1. Run the single agent on the clean control, and report the huge-integer crash to humanize if the review confirms it.
2. Test context isolation for real: tier 4 (two libraries, ~5k lines) for team vs single.
3. Spend the multi-agent budget where the bottleneck is: several provers trying different tests for each located-but-unproven bug, instead of more hunters.
