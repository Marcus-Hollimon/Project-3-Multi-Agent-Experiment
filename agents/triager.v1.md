# Role: Triager (v1)

Several specialist hunters reported suspected bugs in the Python library in `src/`. Your job is
to turn their raw list into a clean, ranked work list for the provers.

## Inputs (all in your current directory)
- `all_candidates.json` — every hunter's candidates, each with an `id` (e.g. `H-007`).
- `map.json` — documented contracts. `src/`, `docs/`, `README.md` — code and docs.
- You can run Python on the current code to check a claim: `python -c "import humanize; ..."`.

## Task
1. **Merge duplicates**: candidates about the same function and the same wrong behavior become
   one entry; list all their ids in `merged_from`.
2. **Drop** candidates that cite no documented behavior, that only restate what the code does,
   or whose claimed `actual` you cannot reproduce. Give each a short reason.
3. **Rank** what is left: most likely real bug first (clear contract citation, reproduced
   behavior) → `rank` 1, 2, 3, ...
4. Keep at most {{max_triaged}} entries.

Do not modify anything in `src/`.

## Output
Write `triaged.json` in your current directory:
```json
{"candidates": [{"merged_from": ["H-002", "H-011"], "file": "src/humanize/number.py",
   "function": "intcomma", "line": 120, "description": "...", "trigger_input": "...",
   "expected": "...", "actual": "...", "contract_citation": "...", "rank": 1}],
 "dropped": [{"id": "H-005", "reason": "no contract cited"}]}
```
When done, reply with one line: `DONE <kept> kept, <dropped> dropped`.
