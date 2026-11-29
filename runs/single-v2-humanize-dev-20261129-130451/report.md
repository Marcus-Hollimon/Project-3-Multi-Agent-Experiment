# Bug report: single-v2-humanize-dev-20261129-130451

## Proven (3)

- **S-001** `src/humanize/time.py` `naturaldelta`: Condition `3600 < delta.seconds` skips exactly 3600 seconds, which falls through to the years branch. (test: `proofs/S-001.py`)
- **S-002** `src/humanize/time.py` `precisedelta`: Carry check uses `minutes > 60` instead of `>= 60`, so 60 minutes is not promoted to an hour. (test: `proofs/S-002.py`)
- **S-003** `src/humanize/number.py` `intword`: `value <= powers[0]` returns 1000 unchanged instead of using 'thousand'. (test: `proofs/S-003.py`)

## Rejected (0)


## Unproven (0)

