# Bug report: multi-v2-humanize-4.17.0-control-20261130-094629

## Proven (5)

- **T-001** `src/humanize/number.py` `ordinal`: float(value) is called to check finiteness, which raises OverflowError for huge ints; only TypeError/ValueError are caught. (test: `proofs/T-001.py`)
- **T-002** `src/humanize/number.py` `apnumber`: float(value) overflow on huge ints; a valid int should return str(value). (test: `proofs/T-002.py`)
- **T-003** `src/humanize/number.py` `fractional`: float(value) overflow on huge ints is not handled. (test: `proofs/T-003.py`)
- **T-004** `src/humanize/number.py` `scientific`: float(value) overflow on huge ints is not caught, only ValueError/TypeError. (test: `proofs/T-004.py`)
- **T-005** `src/humanize/number.py` `intword`: Same float() overflow on huge ints; the docs say it supports googol and returns str(value) for uncoercible values, not a crash. (test: `proofs/T-005.py`)

## Rejected (0)


## Unproven (1)

- **T-006** `src/humanize/time.py` `_date_and_delta`: round(inf) raises OverflowError, which is not caught, so naturaltime(inf) and precisedelta(inf) crash. naturaldelta(inf) returns 'inf' unchanged, and nan is returned unchanged by all of them. (prover could not prove it)
