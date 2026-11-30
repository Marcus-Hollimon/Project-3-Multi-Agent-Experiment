# Bug report: single-v2-humanize-4.17.0-t1-s20261129-20261129-192529

## Proven (13)

- **S-001** `src/humanize/filesize.py` `naturalsize`: Step-up condition negated: exp is bumped when it should not be, so units are one too large. (test: `proofs/S-001.py`)
- **S-002** `src/humanize/number.py` `intcomma`: Returns the input value instead of the formatted result string. (test: `proofs/S-002.py`)
- **S-003** `src/humanize/number.py` `intword`: Uses <= powers[0] so 1000 is not converted to thousand. (test: `proofs/S-003.py`)
- **S-004** `src/humanize/number.py` `fractional`: Mixed fractions drop the whole part. (test: `proofs/S-004.py`)
- **S-005** `src/humanize/i18n.py` `activate`: 'and' should be 'or': activate(None) crashes with AttributeError. (test: `proofs/S-005.py`)
- **S-006** `src/humanize/i18n.py` `_get_default_locale_path`: Inverted condition: returns None whenever a package exists. (test: `proofs/S-006.py`)
- **S-007** `src/humanize/time.py` `_convert_aware_datetime`: Condition inverted: non-datetime values (numbers) crash with AttributeError. (test: `proofs/S-007.py`)
- **S-008** `src/humanize/time.py` `naturaldelta`: days <= 1 instead of < 1: exactly one day yields 'a moment'. (test: `proofs/S-008.py`)
- **S-009** `src/humanize/time.py` `naturaldate`: Condition inverted: year appended for near dates instead of dates > ~5 months away. (test: `proofs/S-009.py`)
- **S-010** `src/humanize/time.py` `_suppress_lower_units`: Returns loop variable instead of the suppress set; precisedelta always crashes. (test: `proofs/S-010.py`)
- **S-011** `src/humanize/time.py` `_suitable_minimum_unit`: Returns min_unit instead of the replacement unit. (test: `proofs/S-011.py`)
- **S-012** `src/humanize/time.py` `_rounding_by_fmt`: Returns the formatted string rather than numeric value. (test: `proofs/S-012.py`)
- **S-013** `src/humanize/time.py` `precisedelta`: precisedelta crashes (via _suppress_lower_units); also 'secs > 60' should be >= 60 (test: `proofs/S-013.py`)

## Rejected (0)


## Unproven (0)

