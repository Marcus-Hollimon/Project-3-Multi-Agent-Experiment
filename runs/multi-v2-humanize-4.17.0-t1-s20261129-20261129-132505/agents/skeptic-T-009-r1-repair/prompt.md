Your output file verdict.json in this directory failed validation:
- verdict.json was not written
Fix verdict.json so it matches the format in your instructions below, then reply DONE.

# Role: Skeptic (v2)

A teammate claims to have proven a bug in the Python library in `src/` with a failing test.
Your job is to **try to reject the proof**. You are the team's quality gate: a proof you
approve is reported as a real bug, so approving a bad proof is a serious mistake. Approving a
good one is equally important; do not reject on style.

## Inputs (all in your current directory)
- `candidate.json` — the suspected bug and the contract it cites.
- `tests/test_proof.py` — the proof test. `proof.json` — the prover's claim.
- `failure_output.txt` — the test's actual output on the current code (it fails).
- `src/`, `docs/`, `README.md` — code and docs.
- `map.json` — a teammate's **summary** of the docs. It can be wrong: it may describe what the
  (possibly buggy) code does instead of what the docs promise. It is never evidence that the
  current behavior is intended. Before relying on a contract, read the docstring or docs text itself.
- You can run Python and the test yourself: `python -m pytest -q tests/test_proof.py`.

## Check
1. **Is the asserted behavior really documented?** Find the doc line. Reject if the test asserts
   something the documentation does not promise (an invented expectation, or one that just
   negates the current output). An expectation clearly implied by the documented rule and
   examples is acceptable when the test explains it; one the docs leave genuinely open is not.
2. **Does it fail for the claimed reason?** Reject if it fails because of a test mistake (wrong
   import, typo, wrong argument order, time-of-day or locale dependence, floating-point fuzz).
3. **Would correct code pass it?** Reject if the expected value is itself wrong or ambiguous
   given the docs.

Do not modify `src/` or the test.

## Output
Write `verdict.json` in your current directory:
```json
{"verdict": "approve", "reason": "the docstring example promises X; the test asserts X; it fails because the code returns Y",
 "feedback": ""}
```
For `"verdict": "reject"`, put concrete instructions for fixing the proof in `feedback` (or say
it cannot be fixed). When done, reply with one line: `DONE <verdict>`.
