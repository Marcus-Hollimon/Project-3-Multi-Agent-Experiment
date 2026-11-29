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
1. **Buggy variant** (what agents saw): `T` must **fail**.
2. **Original**: `T` must **pass**.
3. **Each single-bug version** (original + bug *i* only): record the bug(s) `T` fails on.

**What counts as "fail" (D-024).** A failure is an *assertion* (`assert`, `pytest.fail`, `pytest.raises` that did not raise) or a *crash* (any other exception while the test runs). Because `T` must also pass on the original, a crash that happens only on the buggy code was caused by the bug, for example the `IndexError` a dropped guard produces. A crash that also happens on the original is never credited: `INVALID_PROOF`, not `FALSE_POSITIVE`. **Its reason label (D-030, student)** is set by where the exception was raised on the original: inside the library's own code, with the same exception as on the buggy code → `fails_on_original`, flagged `possible_preexisting` (the agent may have found a real bug that was already in the library, not a planted one); anywhere else, e.g. in the test file (a typo, a wrong API call) → `broken_test`. Possible pre-existing bugs are listed separately in the metrics (`possible_preexisting`, `possible_preexisting_ids`) and on the site. They still count in `invalid_proof` and against precision, as pre-registered, because no script can confirm they are real bugs. A secondary figure, `precision_excl_preexisting` (D-031, student), leaves them out of the denominator; the site shows it beside the official precision, clearly labelled as secondary. Collection errors (a bad import), fixture errors and timeouts make a proof invalid. Skipped and xfail tests are ignored; a file with no test left is invalid.

*Why not the first-draft rule* ("the exception must come from the library's own code"): the self-check below showed that it rejects real proofs whenever the bug's effect surfaces inside a third-party library (for example, freezegun receiving a wrong datetime). "Passes on the original" is the cleaner and stronger test of cause.

Verdicts:
| Verdict | Rule |
|---|---|
| `TRUE_POSITIVE (bug_id)` | (1) fails, (2) passes, and (3) fails on exactly one bug version `i`. Matched to `bug_id = i` |
| `TRUE_POSITIVE_MULTI` | as above but fails on more than one bug version. Credited to the bug the finding's function/line points to, and flagged |
| `FALSE_POSITIVE` | (2) also fails: the test asserts something the original doesn't do |
| `INVALID_PROOF` | (1) does not fail by assertion (passes, errors or times out) |
| `CONTROL_ALARM` | any proven finding on a clean control run. Reviewed by hand: `false_alarm` or `real_upstream_bug` |
| `UNATTRIBUTED` | (1) fails and (2) passes, but `T` fails on no single-bug version: it only catches a combination of bugs. Not credited to any bug, reported separately (D-024) |
| `NOT_TESTED` | an `unproven` finding: there is no test to run |

Several findings matching the same bug count once toward recall. The extras count as **duplicates**, reported, not penalized in precision.

## Metrics (per run)
- **Recall** = distinct bugs matched / bugs planted, reported overall, for injected only, and for historical only.
- **Precision** = TRUE_POSITIVE findings / proven findings.
- **Skeptic agreement** = share of proofs where the Skeptic's call matches the grader's verdict. This tells us how trustworthy the system would be *without* an oracle.
- **Unproven rate**, **duplicate rate**, **control false alarms**.
- **Cost:** total input, output and cache tokens, per agent role. Wall-clock time.
- **Efficiency:** proven true bugs per 100k tokens.

Because LLM runs vary, each configuration runs **at least 3 times** (same benchmark, same settings). We report the mean and the min–max.

## Implementation (`harness/grade.py`)
- **Input** `runs/<run_id>/report.json`: `{"benchmark_id", "findings": [{"id", "state", "file", "function", "line", "test_file", "skeptic"}]}`. `test_file` is relative to the run folder. **Output** `grade.json`. The grader refuses to overwrite an existing grade (append-only).
- Every proof file runs in **one pytest process per code version**, with no project config. A small plugin records how each test ended (assertion, crash, skip, collection error). That makes 2 + (number of bugs) processes per run, about 45 s for 20 bugs. A hanging proof triggers a re-run of each file on its own with a timeout, so one bad proof can't sink the others.
- Single-bug versions are made from the sealed `single/<bug>.patch` with `git apply` on a fresh copy of the original.
- `TRUE_POSITIVE_MULTI` credit: the hit bug in the function the finding names, else the nearest by line in the same file, else the lowest id.
- The leak check is `harness/leakcheck.py <workspace>`. It flags any workspace file whose bytes equal a hidden file (renaming doesn't help), or that is named `manifest.json`/`candidate_log.json`. Empty files are skipped.

## Testing the grader itself ("who validates the validator")
`harness/tests/` must include fixture cases with known answers:
- a correct proof → `TRUE_POSITIVE` with the right `bug_id`
- a test that also fails on the original → `FALSE_POSITIVE`
- a test with an import error → `INVALID_PROOF`
- a test that passes on the buggy code → `INVALID_PROOF`
- a test that catches two bugs → `TRUE_POSITIVE_MULTI`
- the leak check: an agent workspace must contain no file from `benchmark/sealed/`
These run in CI. Their results are shown on the site's Validation page.

**Status (2026-11-29):** `harness/tests/test_grade.py` covers every case above on a toy library with two known bugs. It also covers a crash caused by the bug (counts), a crash in a broken test (invalid), a skipped sibling test (ignored), a skip-only file (invalid), a missing test file, a hanging proof, duplicates, per-source recall, skeptic agreement and append-only. It also leak-checks every real built `work/` folder. 23 tests pass.

**End-to-end self-check on the real benchmarks** (`harness/selfcheck_oracle.py`, no agents). For every planted bug, the "proof" is humanize's own hidden test that kills it, chosen from tests that pass on the original. A correct grader must give recall 1.0 and precision 1.0, and the same proofs on the clean control must all be `INVALID_PROOF`. **Result: all three benchmarks pass** (dev 3/3, official 20/20, historical 8/8), and every bug has at least one hidden test that passes on the original. This self-check caught one grader bug and one over-strict rule before any agent ran:
- a timeout keyed by file path instead of finding id;
- the first-draft crash rule.

Both are fixed, and the superseded check runs are kept with an `INVALID.json` marker. The check folders name the bugs' killing tests, so they are git-ignored until the reveal (D-025).
humanize skips 146 of its own translation tests here, because the `.mo` files aren't compiled. That is the same for every code version, so it doesn't bias anything, but those tests can't serve as proofs.
