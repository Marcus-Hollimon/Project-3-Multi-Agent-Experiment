# Results

Generated tables come from `python harness/compare.py --benchmark <id>` (script only; mean and range over
complete, graded runs). The raw numbers are in `results/compare-<id>.json`; every run is in `runs/`.

## Tier 1: `humanize-4.17.0-t1-s20261129` (20 injected bugs, official seed, D-022)

All runs: Sonnet 5.5, medium effort, prompts v2 (team) and single v2 (baseline, D-033). 3 runs per system.

| Metric | multi-v2 (n=3) | multi-v2-generalist (n=3) | multi-v2-no-prover (n=3) | multi-v2-no-skeptic (n=3) | single-v2 (n=3) |
|---|---|---|---|---|---|
| Recall (proven) | 0.583 (0.4–0.7) | 0.7 (0.6–0.75) | — | 0.667 (0.65–0.7) | 0.6 |
| Precision (official) | 0.978 (0.933–1) | 0.978 (0.933–1) | — | 0.897 (0.875–0.933) | 0.949 (0.923–1) |
| Precision excl. pre-existing | 0.978 (0.933–1) | 0.978 (0.933–1) | — | 0.897 (0.875–0.933) | 0.949 (0.923–1) |
| False positives | 0 | 0.333 (0–1) | 0 | 0.333 (0–1) | 0 |
| Invalid proofs | 0.333 (0–1) | 0 | 0 | 1.33 (1–2) | 0.667 (0–1) |
| Possible pre-existing | 0 | 0 | 0 | 0 | 0 |
| Unproven | 3 (0–6) | 1.33 (0–2) | 15.7 (14–17) | 0 | 0.333 (0–1) |
| Claims | 16 (15–17) | 16.3 (15–17) | 15.7 (14–17) | 16 (15–17) | — |
| Claims not at a planted bug | 0 | 0 | 0 | 0 | — |
| Recall (claims, by location) | 0.8 (0.75–0.85) | 0.75 (0.65–0.8) | 0.75 (0.7–0.8) | 0.733 (0.7–0.75) | — |
| Cost (USD) | 2.02 (1.74–2.47) | 1.52 (1.35–1.62) | 1.38 (1.24–1.47) | 1.8 (1.75–1.87) | 0.234 (0.226–0.239) |
| Agent calls | 45.3 (40–49) | 39 (35–42) | 12 | 28.7 (28–30) | 1 |
| Wall time (min) | 6.6 (4.7–7.8) | 5.4 (4.8–6.1) | 4.23 (3.5–4.7) | 5.5 (5–6) | 1.47 (1.4–1.6) |

"Recall (proven)" credits only proofs the grader confirmed (fail on buggy, pass on original, attributed to a
planted bug). "Claims" are the triaged candidates, scored by location only (D-034); the single agent has
no separate claim list. `no-prover` has no proofs, so it has no proof metrics.

### What the numbers say (factual reading, n = 3 per system)

- **The single agent matches the team at about 1/8 of the cost.** Recall 0.60 in all 3 runs vs the
  team's 0.58 (0.40–0.70); precision 0.95 vs 0.98; 0 false positives each; $0.23 vs $2.02 per run;
  1.5 vs 6.6 minutes. Its budget cap was the team mean ($2.02); it used 12% of it and reported
  `5/5` modules covered.
- **Why one agent does so well here:** its tool log shows it reading the five modules and running the
  docstring examples against the code. Many tier-1 mutations break a documented example, so they can be
  found and proven with a few commands. No leak: it read only `src/`, `docs/` and `README.md`.
- **Removing the Skeptic** raised recall (0.58 → 0.67) and lowered precision (0.98 → 0.90; invalid
  proofs 0.33 → 1.33, false positives 0 → 0.33). It is a recall/precision trade-off, not a free gain.
- **Specialization did not help:** one generalist hunter per shard reached recall 0.70 (0.60–0.75)
  vs 0.58 for the team (four specialists per shard, plus a generalist in 2 of 3 runs, D-041), at lower cost ($1.52 vs $2.02).
- **The "ordinary AI reviewer" (no-prover) made no false alarms here:** all of its claims named a
  function with a planted bug (location recall 0.75). On tier 1 the false-alarm problem the project set
  out to fix did not appear. Under D-034's generous rule a claim at the right function with the wrong
  reason still counts as a hit, so this is an upper bound on its accuracy.
- **Variance is large for the team:** recall 0.40–0.70 across 3 identical runs; 3 runs cannot rank
  systems whose means differ by less than that spread.
- The pre-set "too easy" rule (team v1 recall ≥ 0.9 and baseline ≥ 0.8, spec 02) is **not** met
  (team 0.58), so no escalation is triggered by rule.

## Tier 3: `humanize-4.17.0-hist` (8 real historical bugs, D-021)

Same models and prompts as tier 1. The single agent's cap was the team's mean here ($1.53). 3 runs per system.

| Metric | multi-v2 (n=3) | single-v2 (n=3) |
|---|---|---|
| Recall (proven) | 0.167 (0.125–0.25) | 0.125 (0–0.25) |
| Precision (official) | 0.611 (0.333–1) | 0.833 (0.667–1) |
| Precision excl. pre-existing | 1 | 0.833 (0.667–1) |
| False positives | 0 | 0.333 (0–1) |
| Invalid proofs | 1 (0–2) | 0 |
| Possible pre-existing | 1 (0–2) | 0 |
| Unproven | 1 (0–2) | 0 |
| Claims | 3.33 (2–5) | — |
| Claims not at a planted bug | 1 (0–2) | — |
| Recall (claims, by location) | 0.25 | — |
| Cost (USD) | 1.53 (1.31–1.71) | 0.487 (0.375–0.559) |
| Agent calls | 20.3 (17–25) | 1 |
| Wall time (min) | 4.4 (3.6–4.8) | 3.1 (2.6–3.5) |

### What the numbers say (n = 3 per system)

- **Both systems mostly fail on real bugs.** The team proved 1.33 of 8 on average (recall 0.17, range
  0.125–0.25); the single agent 1 of 8 (0.125, range 0–0.25; one run proved nothing). Compare tier 1:
  0.58 and 0.60. The difficulty ladder (spec 02) now has its answer: injected one-token bugs are mostly
  found, real regressions mostly are not.
- **The team is slightly ahead, but within the noise.** Its range (0.125–0.25) overlaps the single
  agent's (0–0.25); with 8 bugs one bug is 0.125 of recall.
- **The team made no false positives**; the single agent made 1 in 3 runs. The team's lower official
  precision (0.61) comes from possible pre-existing bugs (D-030: 3 across its runs, crashes inside the
  original library), not from invented ones; excluding them it is 1.0 vs 0.83.
- **The cost gap is smaller here:** $1.53 vs $0.49 (about 3×, against 8× on
  tier 1). The single agent spent 32% of its cap and again reported `5/5` modules covered.
- Few claims at all: the team triaged only 2–5 candidates per run (vs ~16 on tier 1); the hunters
  rarely suspected these functions. 1 of its claims per run on average was not at a planted bug.

## After the reveal: which bugs were found (D-036)

Counts are official runs that proved the bug, out of 3 per system (from each run's `found_bug_ids`). Full table with each bug's code change: the site's Benchmark page.

**Tier 1 (20 injected bugs).**
- Never proven by any system: INJ-012 (`time._date_and_delta`, wrong constant) and INJ-014 (`time.naturaltime`, wrong constant).
- 12 bugs were proven by all four proving systems in at least 2 of 3 runs (6 in every run). The averages are mostly made of these.
- Proven by a team variant but never by the single agent: INJ-004 (`lists.natural_list`, team 2/3), INJ-005 (`number._format_not_finite`, no-skeptic 1/3), INJ-009 (`number.scientific`, generalist 2/3, no-skeptic 1/3), INJ-011 (`time.Unit.__lt__`, team 1/3), INJ-019 (`time.precisedelta`, generalist 2/3, no-skeptic 1/3).
- Proven by the single agent but by no team variant: none.
- So the team's breadth shows up on a few harder bugs, but not reliably within one configuration, which is why the mean recall ties.

**Tier 3 (8 historical bugs).**
- Never proven: HIST-001 (tz-aware dates), HIST-002 (`naturalsize` rounding rollover), HIST-004 (`naturaldelta` year truncation), HIST-008 (far-future `OverflowError`).
- HIST-003 (`fractional`): team 2/3, single 2/3. HIST-005 (`intword` carry) and HIST-007 (`intcomma` overflow): team 1/3 each, single 0. HIST-006 (`metric` digit): single 1/3, team 0.

## Clean control: `humanize-4.17.0-control` (unmodified library, D-039)

| Metric | multi-v2 (n=3) |
|---|---|
| Proven findings = control alarms | 1.67 (0–5); per run 0, 5, 0 |
| Unproven | 2 (1–4) |
| Suspicions raised (triaged claims) | 3.67 (1–6) |
| Cost (USD) | 1.40 (1.26–1.55) |
| Wall time (min) | 4.0 (3.7–4.5) |

The 5 alarms (one run) are OverflowError crashes on `10**400` in five `number.py` functions whose docstrings promise a string; the student reviewed them as a **real upstream bug** (PROMPT_LOG 034, `results/control_review.json`). Source: `results/compare-humanize-4.17.0-control.json`.

## Tier 1, fresh seed: `humanize-4.17.0-t1-s20261202` (iteration 2, D-040)

A second tier-1 build (20 injected bugs, seed = build date, sealed before any run), used to test v3. 3 runs per system; single-agent budget = mean `multi-v2` cost here ($2.26).

| Metric | multi-v2 (n=3) | multi-v3 (n=3) | single-v2 (n=3) |
|---|---|---|---|
| Recall (proven) | 0.733 (0.65–0.8) | 0.717 (0.65–0.75) | 0.683 (0.65–0.75) |
| Precision (official) | 0.957 (0.929–1) | 0.976 (0.929–1) | 0.933 (0.929–0.938) |
| False positives | 0 | 0 | 0 |
| Invalid proofs | 0.333 (0–1) | 0.333 (0–1) | 1 |
| Unproven | 1 (0–2) | 0.667 (0–1) | 0 |
| Claims | 16.3 (16–17) | 15.3 (14–16) | — |
| Recall (claims, by location) | 0.8 (0.75–0.85) | 0.733 (0.7–0.75) | — |
| Cost (USD) | 2.26 (2.18–2.37) | 1.47 (1.2–1.68) | 0.207 (0.193–0.218) |
| Agent calls | 47.3 (44–50) | 38.7 (33–42) | 1 |
| Wall time (min) | 7.7 (7.3–8) | 7.3 (5.5–8.4) | 1.53 (1.4–1.7) |

- v3 (2 generalist hunters + a second prover) matched v2 (10 hunters) on recall and precision at 35% lower cost; the second prover was triggered twice in 3 runs and proved neither. Details and verdict: `specs/ITERATIONS.md`, iteration 2.
- The single agent again came close to the team (0.68 vs 0.73) at about 1/11 of the cost.
- Hunter composition (D-041): `multi-v2` here, and in 2 of the 3 tier-1 runs above, used 4 specialists + 1 generalist per shard.
