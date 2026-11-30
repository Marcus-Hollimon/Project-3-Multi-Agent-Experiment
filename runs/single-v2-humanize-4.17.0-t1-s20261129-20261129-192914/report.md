# Bug report: single-v2-humanize-4.17.0-t1-s20261129-20261129-192914

## Proven (13)

- **S-001** `src/humanize/filesize.py` `naturalsize`: Suffix-step-up condition is inverted, so exp is incremented in the normal case (wrong unit/IndexError for big values). (test: `proofs/S-001.py`)
- **S-002** `src/humanize/number.py` `intcomma`: Returns the input value instead of the formatted result. (test: `proofs/S-002.py`)
- **S-003** `src/humanize/number.py` `intword`: `<= powers[0]` treats 1000 as below the thousand threshold. (test: `proofs/S-003.py`)
- **S-004** `src/humanize/number.py` `fractional`: Mixed fraction drops the whole part when whole_number is nonzero. (test: `proofs/S-004.py`)
- **S-005** `src/humanize/number.py` `metric`: No scientific fallback for huge/tiny values; crashes with IndexError. (test: `proofs/S-005.py`)
- **S-006** `src/humanize/i18n.py` `activate`: `and` instead of `or` and also crashes on None (None.startswith). (test: `proofs/S-006.py`)
- **S-007** `src/humanize/i18n.py` `_get_default_locale_path`: Inverted condition returns None when package exists, so default path is never found. (test: `proofs/S-007.py`)
- **S-008** `src/humanize/time.py` `_convert_aware_datetime`: Condition inverted: calls .timestamp() on non-datetimes (numbers) instead of converting aware datetimes. (test: `proofs/S-008.py`)
- **S-009** `src/humanize/time.py` `_suitable_minimum_unit`: Returns min_unit instead of the found greater unit. (test: `proofs/S-009.py`)
- **S-010** `src/humanize/time.py` `_suppress_lower_units`: Returns the loop variable `unit` instead of the suppress set. (test: `proofs/S-010.py`)
- **S-011** `src/humanize/time.py` `naturaldate`: Condition inverted: year appended for near dates rather than dates >~5 months away. (test: `proofs/S-011.py`)
- **S-012** `src/humanize/time.py` `naturaldelta`: `days <= 1` makes exactly one day with 0 seconds yield 'a moment'. (test: `proofs/S-012.py`)
- **S-013** `src/humanize/time.py` `_rounding_by_fmt`: Returns formatted string instead of int/float value. (test: `proofs/S-013.py`)

## Rejected (0)


## Unproven (1)

- **S-014** `src/humanize/time.py` `precisedelta`: Promotion uses `secs > 60` instead of `>= 60` so 60 seconds is not promoted to a minute. (agent could not prove it)
