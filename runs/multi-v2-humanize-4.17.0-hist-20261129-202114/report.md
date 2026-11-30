# Bug report: multi-v2-humanize-4.17.0-hist-20261129-202114

## Proven (2)

- **T-001** `src/humanize/number.py` `intword`: Just below a power threshold, value rounds to 1000.0 of the lower unit instead of '1.0' of the next unit; the float equality check against the int power misses it. (test: `proofs/T-001.py`)
- **T-002** `src/humanize/number.py` `fractional`: When the fractional part rounds up to 1 via limit_denominator(1000), the result is an improper 'N 1/1' (or '1/1') instead of the next whole number. (test: `proofs/T-002.py`)

## Rejected (0)


## Unproven (1)

- **T-003** `src/humanize/time.py` `_date_and_delta`: round(inf) raises OverflowError, which is not caught (only ValueError/TypeError), so naturaltime/precisedelta crash on inf while naturaldelta returns 'inf'. Low confidence: may be upstream behaviour. (prover could not prove it)
