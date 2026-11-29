# Bug report: multi-v2-humanize-dev-20261129-122313

## Proven (4)

- **T-001** `src/humanize/time.py` `naturaldelta`: Hour branch uses `3600 < delta.seconds`, so exactly 3600 seconds matches no branch and falls through to the years fallback (3599 and 3601 both give 'an hour'). (test: `proofs/T-001.py`)
- **T-002** `src/humanize/time.py` `precisedelta`: Rounding carry uses `minutes > 60` instead of `>= 60`, so minutes that round up to exactly 60 are not promoted to an hour (seconds>=60 and hours>=24 use >=). (test: `proofs/T-002.py`)
- **T-003** `src/humanize/number.py` `intword`: Check `value <= powers[0]` returns exactly 1000 (and -1000) unconverted, while 1001 gives '1.0 thousand'. Should be `<`. (test: `proofs/T-003.py`)
- **T-004** `src/humanize/time.py` `_date_and_delta`: round(inf) raises OverflowError, which is not caught (only ValueError, TypeError), so naturaltime and precisedelta crash on infinite floats. naturaldelta(inf) returns 'inf'. (test: `proofs/T-004.py`)

## Rejected (0)


## Unproven (0)

