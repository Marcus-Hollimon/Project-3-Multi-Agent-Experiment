# Bug report: multi-v2-humanize-dev-20261129-122719

## Proven (9)

- **T-001** `src/humanize/time.py` `naturaldelta`: `3600 < delta.seconds` skips exactly 3600s; falls through to years code. (test: `proofs/T-001.py`)
- **T-002** `src/humanize/time.py` `precisedelta`: `minutes > 60` should be `>= 60`; rounded 60 minutes not promoted to an hour. (test: `proofs/T-002.py`)
- **T-003** `src/humanize/number.py` `intword`: `value <= powers[0]` leaves exactly 1000 unconverted while 1001 becomes '1.0 thousand'. (test: `proofs/T-003.py`)
- **T-004** `src/humanize/time.py` `precisedelta/naturaltime`: inf float raises OverflowError instead of being returned unchanged (naturaldelta(inf) returns 'inf'). (test: `proofs/T-004.py`)
- **T-005** `src/humanize/number.py` `ordinal`: float() on huge int overflows; long digit string gives '+Inf'. (test: `proofs/T-005.py`)
- **T-006** `src/humanize/number.py` `intword`: isfinite(float(value)) raises OverflowError for huge ints. (test: `proofs/T-006.py`)
- **T-007** `src/humanize/number.py` `apnumber`: float() overflow on huge int, uncaught. (test: `proofs/T-007.py`)
- **T-008** `src/humanize/number.py` `fractional`: float() overflow on huge int, uncaught. (test: `proofs/T-008.py`)
- **T-009** `src/humanize/filesize.py` `naturalsize`: Huge int raises OverflowError; nan raises ValueError; inf gives 'inf QB'. (test: `proofs/T-009.py`)

## Rejected (0)


## Unproven (0)

