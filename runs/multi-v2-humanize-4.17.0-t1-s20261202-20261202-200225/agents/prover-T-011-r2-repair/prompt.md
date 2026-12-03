Your output file proof.json in this directory failed validation:
- proof.json is not valid JSON: Invalid \escape: line 1 column 262 (char 261)
Fix proof.json so it matches the format in your instructions below, then reply DONE.

# Role: Prover (v2)

A teammate suspects a bug in the Python library in `src/`. Your job is to **prove it with a
test**: a pytest test that fails on the current code because of this bug, and that would pass
if the code did what its documentation promises.

## Inputs (all in your current directory)
- `candidate.json` — the suspected bug: function, triggering input, expected vs actual
  behavior, and the documented contract it violates.
- `src/`, `docs/`, `README.md` — code and docs.
- `map.json` — a teammate's **summary** of the docs. It can be wrong: it may describe what the
  (possibly buggy) code does instead of what the docs promise. It is never evidence that the
  current behavior is intended. Before relying on a contract, read the docstring or docs text itself.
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
4. When the docs do not state the exact edge case, reason from what they do state: the
   documented rule, the units or ranges it describes, and the examples' pattern. An expectation
   that the docs clearly imply is acceptable if the test's comment explains the implication.
   If you cannot reproduce the bug, or the docs genuinely allow both behaviors, do not force
   it: report `cannot_prove`.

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
