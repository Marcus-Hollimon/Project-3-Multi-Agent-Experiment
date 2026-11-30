# Bug report: multi-v2-no-skeptic-humanize-4.17.0-t1-s20261129-20261129-192529

## Proven (16)

- **T-001** `src/humanize/filesize.py` `naturalsize`: Inverted step-up/rounding-carry condition: exp incremented in the normal case, wrong unit; IndexError for huge values (test: `proofs/T-001.py`)
- **T-002** `src/humanize/number.py` `intcomma`: Returns the input value instead of the formatted string (test: `proofs/T-002.py`)
- **T-003** `src/humanize/number.py` `fractional`: Whole part dropped from mixed fraction when whole number nonzero (test: `proofs/T-003.py`)
- **T-004** `src/humanize/number.py` `fractional`: Pure fractions get a spurious '0 ' prefix (test: `proofs/T-004.py`)
- **T-005** `src/humanize/time.py` `_suppress_lower_units`: Returns loop variable `unit` instead of the extended `suppress` set; precisedelta crashes for every call (test: `proofs/T-005.py`)
- **T-006** `src/humanize/time.py` `_convert_aware_datetime`: Condition inverted: .timestamp() called on non-datetime values, aware datetimes not converted (test: `proofs/T-006.py`)
- **T-007** `src/humanize/time.py` `naturaldelta`: `days <= 1` sends >=1-day deltas into sub-day branch; `days == 1` -> 'a day' unreachable (test: `proofs/T-007.py`)
- **T-008** `src/humanize/time.py` `naturaldate`: Year-append condition inverted: near dates get year, dates >~5 months away don't (test: `proofs/T-008.py`)
- **T-009** `src/humanize/i18n.py` `activate`: `and` instead of `or`: activate(None) dereferences None (test: `proofs/T-009.py`)
- **T-010** `src/humanize/i18n.py` `_get_default_locale_path`: Inverted `if package`: returns None when package exists, bundled locale never found (test: `proofs/T-010.py`)
- **T-011** `src/humanize/time.py` `_suitable_minimum_unit`: Returns min_unit instead of found greater unit when min unit suppressed (test: `proofs/T-011.py`)
- **T-012** `src/humanize/time.py` `_rounding_by_fmt`: Returns formatted string `result` instead of parsed int/float (test: `proofs/T-012.py`)
- **T-013** `src/humanize/number.py` `intword`: `value <= powers[0]` so exactly 1000 isn't converted to thousand (test: `proofs/T-013.py`)
- **T-014** `src/humanize/lists.py` `natural_list`: Empty input returns ' ' instead of '' (test: `proofs/T-014.py`)
- **T-015** `src/humanize/number.py` `metric`: Huge/tiny values raise IndexError instead of falling back to scientific() (test: `proofs/T-015.py`)
- **T-016** `src/humanize/number.py` `_format_not_finite`: -inf returns '' instead of '-Inf' (test: `proofs/T-016.py`)

## Rejected (0)


## Unproven (0)

