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
  vs 0.58 for four specialists, at lower cost ($1.52 vs $2.02).
- **The "ordinary AI reviewer" (no-prover) made no false alarms here:** all of its claims named a
  function with a planted bug (location recall 0.75). On tier 1 the false-alarm problem the project set
  out to fix did not appear. Under D-034's generous rule a claim at the right function with the wrong
  reason still counts as a hit, so this is an upper bound on its accuracy.
- **Variance is large for the team:** recall 0.40–0.70 across 3 identical runs; 3 runs cannot rank
  systems whose means differ by less than that spread.
- The pre-set "too easy" rule (team v1 recall ≥ 0.9 and baseline ≥ 0.8, spec 02) is **not** met
  (team 0.58), so no escalation is triggered by rule.
