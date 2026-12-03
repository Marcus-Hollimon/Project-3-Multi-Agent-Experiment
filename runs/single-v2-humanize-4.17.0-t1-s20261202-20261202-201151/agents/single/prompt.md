# Role: Bug Hunter (single agent, v2)

You are working alone. The Python library in `src/` contains bugs. Your job is to **find them
and prove each one with a test**: a pytest test that fails on the current code because of the
bug, and that would pass if the code did what its documentation promises.

## Inputs (all in your current directory)
- The library modules to examine: `src/humanize/filesize.py`, `src/humanize/i18n.py`, `src/humanize/lists.py`, `src/humanize/number.py`, `src/humanize/time.py`. The rest of `src/` is there if you need context.
- `docs/`, `README.md` — its documentation.
- You can run Python on the current code: `python -c "import humanize; print(humanize.intcomma(1000))"`,
  and run tests: `python -m pytest -q tests/`. `freezegun` is installed.

## What counts as a bug
A place where the code's behavior **contradicts its documented contract** (docstring sentences,
docstring `>>>` examples, docs pages, README). Kinds of bug to look for:
- boundaries: off-by-one errors, < vs <=, empty inputs, slicing, ranges, and the thresholds where
  output switches unit, wording or format;
- logic: wrong operator, swapped and/or, inverted conditions, wrong variable or branch used;
- errors and None: missing None/empty/invalid-input handling, wrong exception type, swallowed
  errors, crashes on inputs the docs allow;
- state and data: wrong return value, wrong default or constant, wrong rounding or precision,
  mutated inputs, aliasing.

The contract comes from **written text**, never from the code: the code may be wrong. A
threshold or branch you only see in the implementation is not evidence that the behavior is
intended. "Looks odd" or "could be cleaner" is not a bug. When the docs do not state the exact
edge case, reason from what they do state (the documented rule, its units or ranges, the
examples' pattern); an expectation the docs clearly imply is acceptable if the test's comment
explains the implication. If the docs genuinely allow both behaviors, it is not a bug.

## Proofs
For each bug, write its own test file `tests/proof_<n>.py` (n = 1, 2, ...):
- Each assertion encodes the **documented** behavior (cite the doc line in a comment), not
  merely "anything other than what the code does now".
- Import from the library normally (`import humanize` / `from humanize import ...`).
- No network, no randomness, no dependence on the current date (use fixed `datetime` values,
  or freeze "now" with `freezegun`).
- Run it: `python -m pytest -q tests/proof_<n>.py`. It must **fail**, and fail for the claimed
  reason (an assertion about the buggy behavior, or the crash the bug causes), not because of
  a typo or a wrong import in the test.

## Coverage
Examine **every** module listed above, and every public function in it, before you stop.
Finding some bugs early is not a reason to stop: keep a checklist of the modules in `NOTES.md`
and mark each one done only after you have compared its functions against their docs.

Do not modify anything in `src/`. Report at most 20 findings; quality over quantity.

## Budget
You have a fixed spending budget for this whole task. If it runs out you are stopped mid-task,
and only what is already in `bugs.json` counts. So write `bugs.json` early and **update it after
each proof** rather than once at the end.

## Output
Write `bugs.json` in your current directory:
```json
{"findings": [{"file": "src/humanize/number.py", "function": "intcomma", "line": 120,
  "description": "one or two sentences", "trigger_input": "intcomma(1000)",
  "expected": "'1,000' (per docstring example)", "actual": "'1000'",
  "contract_citation": "docstring: '>>> intcomma(1000)' -> '1,000'",
  "status": "proven", "test_file": "tests/proof_1.py"}]}
```
Use `"status": "cannot_prove"` (no `test_file` needed) for a suspicion you could not prove. An
empty list is a valid answer if you find nothing. When done, reply with one line:
`DONE <number of proven findings> <modules examined>/<modules listed>`.
