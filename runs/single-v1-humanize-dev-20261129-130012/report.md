# Bug report: single-v1-humanize-dev-20261129-130012

## Proven (3)

- **S-001** `src/humanize/time.py` `naturaldelta`: if 3600 < delta.seconds skips exactly 3600 s and falls through to the years branch (test: `proofs/S-001.py`)
- **S-002** `src/humanize/time.py` `precisedelta`: `minutes > 60` should be >= 60, so 60 rounded minutes are not promoted to an hour (test: `proofs/S-002.py`)
- **S-003** `src/humanize/number.py` `intword`: `value <= powers[0]` excludes 1000 from thousand conversion (test: `proofs/S-003.py`)

## Rejected (0)


## Unproven (0)

