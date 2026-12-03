# Bug report: single-v2-humanize-4.17.0-t1-s20261202-20261202-201151

## Proven (15)

- **S-001** `src/humanize/lists.py` `natural_list`: Two-item case uses item_list[1] twice. (test: `proofs/S-001.py`)
- **S-002** `src/humanize/filesize.py` `naturalsize`: Rounding carry check uses > base instead of >=, so 1000.0 kB isn't promoted. (test: `proofs/S-002.py`)
- **S-003** `src/humanize/number.py` `intcomma`: String branch returns non-finite text when the value IS finite (inverted condition). (test: `proofs/S-003.py`)
- **S-004** `src/humanize/number.py` `fractional`: Missing whole_number==0 case; prints '0 3/10'. (test: `proofs/S-004.py`)
- **S-005** `src/humanize/number.py` `clamp`: Callable check inverted; callable format raises ValueError. (test: `proofs/S-005.py`)
- **S-006** `src/humanize/number.py` `metric`: exponent > 3 should be >= 3, so 1500 gets no kilo prefix. (test: `proofs/S-006.py`)
- **S-007** `src/humanize/i18n.py` `activate`: Inverted condition: translation only loaded if already cached -> KeyError. (test: `proofs/S-007.py`)
- **S-008** `src/humanize/time.py` `naturaldelta`: 3600 < delta.seconds excludes exactly 3600 seconds, falling through to '0 years'. (test: `proofs/S-008.py`)
- **S-009** `src/humanize/time.py` `_convert_aware_datetime`: 'or' instead of 'and': numbers lack tzinfo -> AttributeError. (test: `proofs/S-009.py`)
- **S-010** `src/humanize/time.py` `naturaldate`: Never appends year; always returns naturalday. (test: `proofs/S-010.py`)
- **S-011** `src/humanize/time.py` `_suitable_minimum_unit`: Returns undefined msg instead of min_unit. (test: `proofs/S-011.py`)
- **S-012** `src/humanize/time.py` `_suppress_lower_units`: Returns min_unit instead of suppress set. (test: `proofs/S-012.py`)
- **S-013** `src/humanize/time.py` `_rounding_by_fmt`: Returns format string instead of computed value. (test: `proofs/S-013.py`)
- **S-014** `src/humanize/time.py` `precisedelta`: Crashes (via _suitable_minimum_unit) so documented example fails. (test: `proofs/S-014.py`)
- **S-015** `src/humanize/number.py` `_format_not_finite`: Condition inverted: +inf yields '-Inf'. (test: `proofs/S-015.py`)

## Rejected (0)


## Unproven (0)

