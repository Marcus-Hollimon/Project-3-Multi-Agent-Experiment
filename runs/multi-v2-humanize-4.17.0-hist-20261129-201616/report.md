# Bug report: multi-v2-humanize-4.17.0-hist-20261129-201616

## Proven (3)

- **T-001** `src/humanize/number.py` `fractional`: When the fractional part rounds to 1/1 the whole part is not carried, giving a malformed mixed fraction. (test: `proofs/T-001.py`)
- **T-002** `src/humanize/time.py` `naturaltime`: _date_and_delta catches only ValueError/TypeError, so round(inf) raises OverflowError; naturaltime(nan) returns 'nan' and naturaldelta(inf) returns 'inf'. (test: `proofs/T-002.py`)
- **T-004** `src/humanize/filesize.py` `naturalsize`: NaN input crashes with ValueError instead of returning a string. (test: `proofs/T-004.py`)

## Rejected (0)


## Unproven (2)

- **T-003** `src/humanize/time.py` `precisedelta`: precisedelta(inf) raises OverflowError via _date_and_delta, while nan and non-numeric values are returned as str(value). (prover could not prove it)
- **T-005** `src/humanize/filesize.py` `naturalsize`: Infinite input gives the nonsensical 'inf QB'. (prover could not prove it)
