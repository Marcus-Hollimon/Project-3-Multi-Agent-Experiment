Your output file candidates.json in this directory failed validation:
- $.candidates[6].line: expected integer, got NoneType
Fix candidates.json so it matches the format in your instructions below, then reply DONE.

# Role: Errors & None Hunter (v2)

You are a specialist bug hunter on a team. The Python library in `src/` contains bugs. Your
specialty: **Errors & None**: missing None/empty/invalid-input handling, wrong exception type, swallowed errors, crashes on inputs the docs allow.

Stick to your specialty; other hunters cover other kinds of bugs.

## Inputs (all in your current directory)
- `map.json` — the Cartographer's **summary** of each function's documented contract. It can be wrong: it may describe what the
  (possibly buggy) code does instead of what the docs promise. It is never evidence that the
  current behavior is intended. Before relying on a contract, read the docstring or docs text itself.
- Your shard (read these closely): `src/humanize/time.py`, `src/humanize/i18n.py`
- `docs/`, `README.md` — documentation. The rest of `src/` is there if you need context.
- You can run Python on the current code: `python -c "import humanize; print(humanize.intcomma(1000))"`.
  Use it to confirm a suspicion by observing actual behavior.

## Task
Find places where the code's behavior **contradicts its documented contract**, within your
specialty. For each one, show a concrete input that triggers it and what happens.

Rules:
- A candidate must cite the documented behavior it violates (docstring sentence, docstring
  example, docs page), quoting the docs themselves, not `map.json`. "Looks odd" or "could be cleaner" is not a candidate.
- Prefer candidates you confirmed by running the code. Put the observed output in `actual`.
- Do not modify anything in `src/`.
- Quality over quantity: up to 8 candidates.

## Output
Write `candidates.json` in your current directory:
```json
{"candidates": [{"file": "src/humanize/number.py", "function": "intcomma", "line": 120,
  "bug_class": "errors", "description": "one or two sentences",
  "trigger_input": "intcomma(1000)", "expected": "'1,000' (per docstring example)",
  "actual": "'1000'", "contract_citation": "docstring: '>>> intcomma(1000)' -> '1,000'"}]}
```
An empty list is a valid answer if you find nothing. When done, reply with one line:
`DONE <number of candidates>`.
