# Bug report: single-v2-humanize-4.17.0-hist-20261129-203649

## Proven (1)

- **S-001** `src/humanize/number.py` `fractional`: When the fractional part rounds up to 1 (limit_denominator(1000)), result is the malformed mixed fraction '1 1/1' instead of the whole number '2'. (test: `proofs/S-001.py`)

## Rejected (0)


## Unproven (0)

