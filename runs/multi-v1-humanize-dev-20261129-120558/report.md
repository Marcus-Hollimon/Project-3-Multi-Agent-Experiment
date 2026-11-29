# Bug report: multi-v1-humanize-dev-20261129-120558

## Proven (3)

- **T-001** `src/humanize/time.py` `naturaldelta`: Branch `3600 < delta.seconds` excludes exactly 3600, so a 1-hour delta falls through to the years/days branch and returns '0 years' (3599 gives 'an hour'). (test: `proofs/T-001.py`)
- **T-003** `src/humanize/time.py` `precisedelta`: After rounding, a unit reaching 60 is not promoted to the next unit (60 minutes should become 1 hour). Also precisedelta(timedelta(minutes=119,seconds=59.9),minimum_unit='minutes',format='%0.0f') gives '1 hour and 60 minutes'. (test: `proofs/T-003.py`)
- **T-004** `src/humanize/time.py` `naturaltime`: naturaltime(inf) raises OverflowError, whereas nan and naturaldelta(inf) return the value unchanged. (test: `proofs/T-004.py`)

## Rejected (0)


## Unproven (3)

- **T-002** `src/humanize/number.py` `intword`: Boundary check uses <= powers[0], so exactly 1000 is returned unformatted while 1001 gives '1.0 thousand'. (prover could not prove it)
- **T-005** `src/humanize/time.py` `precisedelta`: precisedelta(inf) raises OverflowError instead of returning str(value) for unconvertible input. (prover could not prove it)
- **T-006** `src/humanize/time.py` `naturaldelta`: Unknown minimum_unit raises raw KeyError instead of the ValueError used for unsupported units (same in precisedelta). Weak contract. (prover could not prove it)
