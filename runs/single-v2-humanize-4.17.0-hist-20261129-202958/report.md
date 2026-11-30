# Bug report: single-v2-humanize-4.17.0-hist-20261129-202958

## Proven (3)

- **S-001** `src/humanize/time.py` `precisedelta`: When minimum_unit='years', the loop `continue`s after formatting years, skipping the `if unit == min_unit: break`, so leftover sub-year units (microseconds) are appended. (test: `proofs/S-001.py`)
- **S-002** `src/humanize/number.py` `metric`: Rounding after choosing digits can add a digit, so the output has more digits than `precision`. (test: `proofs/S-002.py`)
- **S-003** `src/humanize/number.py` `fractional`: When the fractional part rounds to 1 (denominator limit), output is an invalid '1 1/1' instead of the next whole number. (test: `proofs/S-003.py`)

## Rejected (0)


## Unproven (0)

