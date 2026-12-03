# Bug report: single-v2-humanize-4.17.0-t1-s20261202-20261202-201145

## Proven (14)

- **S-001** `src/humanize/lists.py` `natural_list`: two-item list repeats the last item (test: `proofs/S-001.py`)
- **S-002** `src/humanize/filesize.py` `naturalsize`: rounding step-up uses > base instead of >= (test: `proofs/S-002.py`)
- **S-003** `src/humanize/number.py` `_format_not_finite`: +inf returns '-Inf' due to inverted condition (test: `proofs/S-003.py`)
- **S-004** `src/humanize/number.py` `intcomma`: isfinite check inverted for strings (test: `proofs/S-004.py`)
- **S-005** `src/humanize/number.py` `clamp`: callable format rejected (test: `proofs/S-005.py`)
- **S-006** `src/humanize/number.py` `metric`: exponent > 3 should be >= 3; no k prefix for 1000-9999 (test: `proofs/S-006.py`)
- **S-007** `src/humanize/number.py` `fractional`: whole part 0 emitted for pure fractions (test: `proofs/S-007.py`)
- **S-008** `src/humanize/number.py` `scientific`: default precision 3 instead of 2 (test: `proofs/S-008.py`)
- **S-009** `src/humanize/time.py` `naturaldelta`: 3600 seconds falls through to years branch (3600 < seconds should be <=) (test: `proofs/S-009.py`)
- **S-010** `src/humanize/time.py` `_convert_aware_datetime`: numbers lack tzinfo -> AttributeError in naturaltime (test: `proofs/S-010.py`)
- **S-011** `src/humanize/time.py` `naturaldate`: never appends year (test: `proofs/S-011.py`)
- **S-012** `src/humanize/i18n.py` `activate`: inverted condition: translation never loaded for new locale -> KeyError (test: `proofs/S-012.py`)
- **S-013** `src/humanize/time.py` `_suitable_minimum_unit`: returns undefined msg instead of min_unit; breaks precisedelta (test: `proofs/S-013.py`)
- **S-014** `src/humanize/time.py` `_suppress_lower_units`: returns min_unit instead of the suppress set (test: `proofs/S-014.py`)

## Rejected (0)


## Unproven (0)

