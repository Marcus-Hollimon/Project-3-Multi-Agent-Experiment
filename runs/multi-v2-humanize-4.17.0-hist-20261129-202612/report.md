# Bug report: multi-v2-humanize-4.17.0-hist-20261129-202612

## Proven (2)

- **T-001** `src/humanize/number.py` `intcomma`: Huge ints raise OverflowError from float() finiteness check. (test: `proofs/T-001.py`)
- **T-002** `src/humanize/number.py` `intword`: Huge ints raise OverflowError from float(value) before int(). (test: `proofs/T-002.py`)

## Rejected (0)


## Unproven (0)

