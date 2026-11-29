# Bug report: multi-v2-humanize-dev-20261129-123227

## Proven (3)

- **T-001** `src/humanize/time.py` `naturaldelta`: Hours branch uses `3600 < delta.seconds`, so exactly 3600s matches neither the minutes branch (<3600) nor hours branch and falls through to the years fallback. Should be `<=`. (test: `proofs/T-001.py`)
- **T-002** `src/humanize/time.py` `precisedelta`: Rounding carry uses `minutes > 60` instead of `>= 60`, so a value rounded to exactly 60 minutes is not promoted to an hour (secs/hours use >=). (test: `proofs/T-002.py`)
- **T-003** `src/humanize/number.py` `intword`: `value <= powers[0]` returns exactly 1000 unscaled while 1001 gives '1.0 thousand'; should be `<`. (test: `proofs/T-003.py`)

## Rejected (0)


## Unproven (2)

- **T-004** `src/humanize/time.py` `naturaldelta`: Final years fallback uses round(delta.days/365) instead of floor, so 2 years 300 days becomes '3 years' while the 1-year branch floors and shows months/days. Contract is only indirect. (prover could not prove it)
- **T-005** `src/humanize/time.py` `_date_and_delta`: round(inf) raises uncaught OverflowError so naturaltime(inf) crashes, while naturaldelta(inf) returns inf unchanged. (prover could not prove it)
