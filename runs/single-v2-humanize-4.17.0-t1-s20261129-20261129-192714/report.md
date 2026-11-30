# Bug report: single-v2-humanize-4.17.0-t1-s20261129-20261129-192714

## Proven (13)

- **S-001** `src/humanize/filesize.py` `naturalsize`: Inverted condition makes exponent always step up one suffix (and IndexError for huge values). (test: `proofs/S-001.py`)
- **S-002** `src/humanize/number.py` `intcomma`: Returns the input value instead of the formatted result. (test: `proofs/S-002.py`)
- **S-003** `src/humanize/number.py` `intword`: <= instead of <: 1000 is not converted to '1.0 thousand'. (test: `proofs/S-003.py`)
- **S-004** `src/humanize/number.py` `fractional`: Mixed fraction drops the whole part. (test: `proofs/S-004.py`)
- **S-005** `src/humanize/number.py` `metric`: No scientific fallback for huge values; IndexError. (test: `proofs/S-005.py`)
- **S-006** `src/humanize/i18n.py` `activate`: 'and' instead of 'or': activate(None) raises AttributeError. (test: `proofs/S-006.py`)
- **S-007** `src/humanize/i18n.py` `_get_default_locale_path`: Inverted `if package` returns None so default path is never found. (test: `proofs/S-007.py`)
- **S-008** `src/humanize/time.py` `naturaldelta`: days <= 1 instead of days < 1, so 1 day 5 hours reported as hours. (test: `proofs/S-008.py`)
- **S-009** `src/humanize/time.py` `_convert_aware_datetime`: Condition inverted: naive datetimes/numbers get .timestamp() called, crashing. (test: `proofs/S-009.py`)
- **S-010** `src/humanize/time.py` `naturaldate`: Inverted condition: year appended for near dates, not far ones. (test: `proofs/S-010.py`)
- **S-011** `src/humanize/time.py` `_suitable_minimum_unit`: Returns min_unit instead of the found unit. (test: `proofs/S-011.py`)
- **S-012** `src/humanize/time.py` `_suppress_lower_units`: Returns last loop `unit` instead of the suppress set; precisedelta crashes with TypeError for any input. (test: `proofs/S-012.py`)
- **S-013** `src/humanize/time.py` `_rounding_by_fmt`: Returns the formatted string instead of the parsed number. (test: `proofs/S-013.py`)

## Rejected (0)


## Unproven (0)

