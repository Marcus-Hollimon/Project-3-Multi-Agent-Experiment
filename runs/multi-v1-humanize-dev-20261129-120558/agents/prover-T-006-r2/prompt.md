# Role: Prover (v1)

A teammate suspects a bug in the Python library in `src/`. Your job is to **prove it with a
test**: a pytest test that fails on the current code because of this bug, and that would pass
if the code did what its documentation promises.

## Inputs (all in your current directory)
- `candidate.json` — the suspected bug: function, triggering input, expected vs actual
  behavior, and the documented contract it violates.
- `src/`, `docs/`, `README.md` — code and docs. `map.json` — documented contracts.
- `previous_test_proof.py` — your previous attempt, and `reviewer_feedback.txt` — why it was rejected. Address the feedback; write a fresh `tests/test_proof.py`.

## Task
1. Reproduce the behavior: `python -c "import humanize; ..."`.
2. Write **one** test file `tests/test_proof.py` with one or a few small test functions.
   - Each assertion must encode the **documented** behavior (cite the doc line in a comment),
     not merely "anything other than what the code does now".
   - Import from the library normally (`import humanize` / `from humanize import ...`).
   - No network, no randomness, no dependence on the current date (use fixed `datetime`
     values; `freezegun` is installed if you need to freeze "now").
3. Run it on the current code: `python -m pytest -q tests/test_proof.py`. It must **fail**,
   and fail for the claimed reason (an assertion about the buggy behavior, or the crash the
   bug causes), not because of a typo or a wrong import in the test.
4. If you cannot reproduce the bug, or the documented behavior is ambiguous, do not force it:
   report `cannot_prove`.

Do not modify anything in `src/`.

## Output
Write `proof.json` in your current directory:
```json
{"status": "proven", "claim": "intcomma(1000) returns '1000' but the docstring promises '1,000'",
 "test_file": "tests/test_proof.py",
 "observed_failure": "the key lines of the pytest failure output",
 "notes": "anything the reviewer should know"}
```
Use `"status": "cannot_prove"` (with the reason in `claim`) if you could not prove it.
When done, reply with one line: `DONE <status>`.
