# 03 — Grading: What Counts as Proof, and the Metrics

Grading is done **only by scripts** (`harness/grade.py`). No LLM is involved at any step.

## Finding states (assigned by the pipeline)
| State | Meaning |
|---|---|
| `proven` | Prover's test fails on the buggy code **and** the Skeptic approved |
| `rejected` | Skeptic rejected the proof after the retry rounds |
| `unproven` | Hunter suspected it, but no failing test was produced |

Only `proven` findings are "reported bugs". `rejected` and `unproven` findings are shown on the site, but never counted as found.

## Oracle checks (assigned by the grader, per proven finding)
For each proof test `T`, the grader runs it in a clean environment against:
1. **Buggy variant** (what agents saw): `T` must **fail** with an assertion error. A crash in the test itself does not count.
2. **Original**: `T` must **pass**.
3. **Each single-bug version** (original + bug *i* only): record the bug(s) `T` fails on.

Verdicts:
| Verdict | Rule |
|---|---|
| `TRUE_POSITIVE (bug_id)` | (1) fails, (2) passes, and (3) fails on exactly one bug version `i`. Matched to `bug_id = i` |
| `TRUE_POSITIVE_MULTI` | as above but fails on more than one bug version. Credited to the bug the finding's function/line points to, and flagged |
| `FALSE_POSITIVE` | (2) also fails: the test asserts something the original doesn't do |
| `INVALID_PROOF` | (1) does not fail by assertion (passes, errors or times out) |
| `CONTROL_ALARM` | any proven finding on a clean control run. Reviewed by hand: `false_alarm` or `real_upstream_bug` |

Several findings matching the same bug count once toward recall. The extras count as **duplicates**, reported, not penalized in precision.

## Metrics (per run)
- **Recall** = distinct bugs matched / bugs planted, reported overall, for injected only, and for historical only.
- **Precision** = TRUE_POSITIVE findings / proven findings.
- **Skeptic agreement** = share of proofs where the Skeptic's call matches the grader's verdict. This tells us how trustworthy the system would be *without* an oracle.
- **Unproven rate**, **duplicate rate**, **control false alarms**.
- **Cost:** total input, output and cache tokens, per agent role. Wall-clock time.
- **Efficiency:** proven true bugs per 100k tokens.

Because LLM runs vary, each configuration runs **at least 3 times** (same benchmark, same settings). We report the mean and the min–max.

## Testing the grader itself ("who validates the validator")
`harness/tests/` must include fixture cases with known answers:
- a correct proof → `TRUE_POSITIVE` with the right `bug_id`
- a test that also fails on the original → `FALSE_POSITIVE`
- a test with an import error → `INVALID_PROOF`
- a test that passes on the buggy code → `INVALID_PROOF`
- a test that catches two bugs → `TRUE_POSITIVE_MULTI`
- the leak check: an agent workspace must contain no file from `benchmark/sealed/`
These run in CI. Their results are shown on the site's Validation page.
