# Iterations (REFINE / ITERATE)

The format is set in `specs/04-experiment.md`. Each entry covers: the weakness observed (with evidence), the hypothesis, the change, the result (mean and range over at least 3 runs), and the verdict.
Tuning uses only the **dev fixture** (`humanize-dev`, 3 bugs). The official benchmark stays sealed until the recorded runs.

---

## Iteration 0: first live dry run (baseline for iteration 1)

- **Run:** `runs/multi-v1-humanize-dev-20261129-120558` (v1 prompts, Sonnet 5.5, medium effort).
- **Mechanics:**
  - complete, not truncated
  - 23 agent calls in 4.4 min wall time
  - **$1.60**: 46k output tokens and 1.6M cache-read tokens
  - 0 schema errors, 0 compactions
  - 5 agents wrote NOTES.md
- **Funnel:** 17 raw candidates → 6 triaged (4 dropped, the rest merged) → 3 proven, 3 unproven.
- **Grade:** recall **0.667** (2/3), precision **0.667**, 1 INVALID_PROOF, 0 false positives, skeptic agreement 0.667.
- **Guard:** 11 of 113 tool calls denied.

## Iteration 1: v1 → v2, "contract laundering"

**Observed weakness:**
- T-002 (`intword`, a boundary at 1000) ended `cannot_prove`. The prover cited `map.json`, whose contract read "Small values (<=1000) returned as plain number", with `contract_source: docstring`.
- The real docstring says no such thing. It says "works best for numbers over 1 million" and gives examples such as `"12400" → "12.4 thousand"`.
- So the Cartographer wrote the code's current behavior into the contract and labeled it as documentation. Every later agent trusted the map, so the map shielded the code it was meant to be checked against.
- This happened even though the v1 prompt already said "describe what the documentation says, not what the code does".

**Hypothesis:**
- To summarize a function compactly, the Cartographer reads the implementation and folds the thresholds it sees into the summary.
- The downstream prompts present `map.json` as "documented contracts", so nobody re-reads the source text.
- A second cause: v1 told the prover to give up whenever the docs are "ambiguous", including edges the docs imply but don't spell out.

**Change (prompts only; schemas and orchestration unchanged):** `agents/*.v2.md`.
- **Cartographer:**
  - Every statement must trace to written text.
  - Thresholds seen only in the code are banned from `contract`.
  - "docs silent on exact boundary" must be said explicitly.
  - A code observation must never be labeled `docstring`.
- **Hunter, triager, prover, skeptic:** `map.json` is described as a teammate's summary that may be wrong and is never evidence that the current behavior is intended. Agents must read the docstring or docs text itself. Hunters must quote the docs, not the map. The triager must not drop a candidate because the map calls the behavior intended.
- **Prover and skeptic:**
  - An expectation the docs **clearly imply** (from their rule, units and examples) is acceptable if the test explains the implication.
  - An expectation the docs leave genuinely open is still `cannot_prove` or a rejection.
- **Overfitting check:** none of the new text mentions `intword`, 1000 or any dev-fixture bug. The rule ("contracts come from text, not code") is general.

**Result** (3 v2 runs: `multi-v2-humanize-dev-20261129-122313`, `-122719`, `-123227`):

| Metric | v1 (1 run) | v2 mean | v2 range |
|---|---|---|---|
| Recall | 0.667 | **1.0** | 1.0–1.0 |
| Precision (pre-registered) | 0.667 | 0.69 | 0.33–1.0 |
| False positives | 0 | 0.33 | 0–1 |
| Possible pre-existing (D-030) | 1 | 2.0 | 0–5 |
| Unproven findings | 3 | 0.67 | 0–2 |
| Cost per run | $1.60 | $1.48 | $1.36–$1.63 |
| Agent calls | 23 | 22.7 | 18–30 |
| Guard denials | 11 | 5.7 | 5–6 |

- The planted bug that v1 missed (the one the map had laundered) was found and proven in all 3 v2 runs.
- The cartographer now writes "docs silent on …" where the docs don't cover an edge case.
- The precision drop comes almost entirely from run `-122719`. There, 5 hunters' findings proved that `inf` crashes `intword`, `apnumber`, `fractional`, `naturalsize` and `naturaltime` with OverflowError. All 5 crash the same way in the original humanize 4.17.0, so they are real pre-existing bugs, labelled by D-030 and not credited.
  - The one false positive (`ordinal(10**400)`, "works for any integer") also fails on the original. It is plausibly a pre-existing bug too, but it fails by assertion, so no script can tell it apart from an invented expectation.
  - Excluding the possible pre-existing ones, the planted-bug precision is 3/3, 3/4 and 3/3.
- All remaining guard denials are real `..` paths used after `cd src`. They are harmless and cost the agent a turn.

**Verdict:** **kept.** v2 is the default.

### Also observed in iteration 0 (not prompt changes)

- **Guard false positives (fixed in code, D-029).** 9 of the 11 denials blocked harmless commands:
  - `...` inside JSON text matched the `..` rule.
  - `~l.617` matched the home-directory rule.
  - A `Read` of Claude Code's own saved long-output file was refused.
  - The rules now match `..` and `~` only as path parts, and allow reads of that agent's own `tool-results` folder. All 11 denials were replayed: the 3 harmless ones are now allowed; real `..` and `$TMP` uses are still denied.
- **T-004 is INVALID_PROOF, but the bug is real upstream behavior.** `naturaltime(float('inf'))` raises OverflowError on the **original** humanize 4.17.0 too, while `naturaldelta(inf)` returns the value unchanged.
  - The grader is right not to credit it, because a proof must pass on the original (D-024).
  - But its reason label `broken_test` is misleading here: the test isn't broken, the bug is pre-existing.
  - The skeptic can't tell planted from pre-existing bugs by design. **Resolved by D-030 (student):** such findings are now labelled `fails_on_original` / `possible_preexisting` and listed separately. The v1 run was re-labelled into `grade.relabel-D030.json`.

## Stopping (spec 04 stop rule)

Tuning stopped after iteration 1 (v2 kept). The dev fixture was saturated: recall 1.0 in 3 of 3 v2 runs, so it could no longer show a gain, and the official benchmarks could not be used for tuning. So the stop was neither "success criteria met" on the official benchmark nor "two iterations without gain"; it was "no measurable signal left on the tuning set". Recorded in `specs/SUMMATIVE.md`, section 1.

## Iteration 2: v2 → v3, "hunters overlap, provers are the bottleneck" (pre-registered 2026-12-02)

Written and committed **before** any v3 run and before any run on the new benchmark.

**Observed weakness** (official tier 1, `humanize-4.17.0-t1-s20261129`, revealed; `results/overlap.json`):
- **Overlap.** Four specialist hunters read each shard (plus one generalist in 2 of the 3 runs, found later: D-041): 67% of their raw candidates were merged as duplicates, and each located bug was named by 3.3 hunters on average. Two generalist hunters located as many bugs (16.3 vs 16.7 of 20) with 8% duplicates.
- **Proving is the bottleneck.** The team named the right function for 80% of bugs but proved 58%. Per run, 3 triaged candidates (0–6) ended unproven and some were rejected; each got one prover sequence only.

**Hypothesis:** the specialists' extra cost buys repeats, not bugs. Moving that budget from finding to proving (a second, independent prover for each candidate the first one could not prove) should raise proven recall at the same or lower cost.

**Change (orchestration only; prompts stay v2; `harness/orchestrate.py --v3`, system `multi-v3`, D-040):**
1. Hunt: one generalist hunter per shard (as the `generalist` variant), with the same total candidate allowance per shard.
2. Prove: when a candidate ends `unproven` or `rejected`, a fresh prover gets one more attempt. It sees the candidate, the map, `previous_attempt.txt` (the earlier outcome and reason) and the earlier test if there was one, and is told to try a different input, example or reading of the docs, or to report `cannot_prove`. Its test still goes through the code pre-check and the Skeptic (up to 2 rounds), exactly like the first attempt.

**Test (fresh, sealed benchmark):** `humanize-4.17.0-t1-s20261202`: 20 injected bugs, seed by the D-022 date rule (the build date), built by the same script and sealed in `benchmark/SEAL.txt` before any run. Nobody has seen its bugs. 3 runs each of `multi-v2`, `multi-v3` and `single-v2` (budget = mean `multi-v2` cost on this benchmark, D-032).

**Prediction:** v3 proven recall > v2 proven recall, precision ≥ 0.9 for both, v3 cost ≤ v2 cost.

**Decision rule (fixed now):** v3 is **kept** if its mean proven recall is higher than v2's, its mean precision is ≥ 0.9 and its mean cost is no higher than v2's. Otherwise it is **reverted** (v2 stays the reference). With 3 runs, a difference smaller than the runs' spread is reported as "no clear difference" either way. Whatever the outcome, tuning stops after this iteration (time budget); recorded as the stop reason.

**Also reported:** v3 vs the single agent; the second attempt's conversion (how many candidates it turned from unproven/rejected into proven); duplicate share and location recall (`harness/overlap.py`, after the reveal).

**Result** (filled in after the runs and the reveal; `results/compare-humanize-4.17.0-t1-s20261202.json`, `results/overlap.json`; 3 runs each, 2026-12-02):

| Metric | multi-v2 | multi-v3 | single-v2 |
|---|---|---|---|
| Recall (proven) | 0.733 (0.65–0.80) | 0.717 (0.65–0.75) | 0.683 (0.65–0.75) |
| Precision (official) | 0.957 (0.929–1) | 0.976 (0.929–1) | 0.933 (0.929–0.938) |
| False positives | 0 | 0 | 0 |
| Unproven | 1 (0–2) | 0.67 (0–1) | 0 |
| Cost per run (USD) | 2.26 (2.18–2.37) | **1.47 (1.20–1.68)** | 0.21 (0.19–0.22) |
| Hunt-stage cost (USD) | 1.01 | 0.25 | — |
| Agent calls | 47.3 | 38.7 | 1 |
| Wall time (min) | 7.7 | 7.3 | 1.5 |
| Hunters / raw candidates | 10 / 64 | 2 / 17.7 | — |
| Raw candidates merged as duplicates | **72%** | **4%** | — |
| Planted bugs some hunter named (of 20) | 17 | 17 | — |
| Recall of the triaged claims, by location | 0.80 | 0.73 | — |

- **Overlap removed, nothing lost in finding.** The two generalist hunters named the same 17 of 20 bug locations as the ten v2 hunters, with 4% duplicates instead of 72%. The hunt stage cost a quarter as much ($0.25 vs $1.01), and the whole run 35% less.
- **The second prover almost never ran.** In 3 v3 runs only 2 candidates ended unproven or rejected after the first attempt, and the second attempt proved neither. On this benchmark the first prover already proved nearly every triaged candidate (v2: 1 unproven per run). The 0.80 → 0.58 drop from location to proof seen on tier 1 did not recur (0.80 → 0.73 for v2 here). So the "proving is the bottleneck" half of the hypothesis is **not supported**: the bugs were lost earlier, by no hunter naming them (3 of 20) and in triage (v3's triaged claims cover 0.73 of the bug locations although its hunters named 0.85).
- **Recall did not rise:** 0.717 vs 0.733, a difference of a third of a bug and well inside both runs' spread.
- **Verdict (pre-registered rule): reverted.** v3's mean recall is not higher than v2's, so v2 stays the reference, although v3 matched it at 35% lower cost with equal precision. Read plainly: no clear difference in bugs found, a clear saving in cost.
- **Single agent again:** recall 0.683 vs the team's 0.733 (one bug fewer on average, within the spread) at about 1/11 of v2's cost. The tier-1 result (a tie at a fraction of the cost) replicated on fresh bugs.

**Found during iteration 2 (D-041):** the v2 team's default hunter list was `list(SPECIALISTS)`, which also contained the `generalist` entry added for the ablation. So 2 of the 3 official tier-1 v2 runs, all tier-3, control, no-skeptic and no-prover runs, and the 3 v2 runs here had **4 specialists + 1 generalist per shard (10 hunters)**, not 8. Each run's `config.json` always recorded its real list, so no number changes; only the description was wrong. It makes the comparison here cleaner: v3 is v2 with the four specialists removed. The default is now the four specialists, named explicitly, with a self-test.

## Stopping after iteration 2

Tuning stopped here, as fixed in the pre-registration (time budget). Iteration 1 was kept (recall 0.67 → 1.0 on the dev fixture); iteration 2 was reverted by its rule (no recall gain), though it showed the specialists cost money without finding more.

