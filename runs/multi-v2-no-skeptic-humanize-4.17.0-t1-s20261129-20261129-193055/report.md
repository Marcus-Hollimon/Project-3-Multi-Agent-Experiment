# Bug report: multi-v2-no-skeptic-humanize-4.17.0-t1-s20261129-20261129-193055

## Proven (15)

- **T-001** `src/humanize/filesize.py` `naturalsize`: Inverted condition: exponent is incremented in the normal case, so every value is scaled one unit too high (and huge values raise IndexError). (test: `proofs/T-001.py`)
- **T-002** `src/humanize/time.py` `_suppress_lower_units`: Function returns the loop variable `unit` instead of the `suppress` set, so precisedelta always crashes. (test: `proofs/T-002.py`)
- **T-003** `src/humanize/number.py` `intcomma`: Function returns the original `value` instead of the formatted `result`, so no commas are ever inserted. (test: `proofs/T-003.py`)
- **T-004** `src/humanize/number.py` `fractional`: When whole part is nonzero, branch prints only numerator/denominator and drops the whole part. (test: `proofs/T-004.py`)
- **T-005** `src/humanize/number.py` `fractional`: When whole part is zero, the mixed-number form is emitted ('0 3/10') instead of the bare fraction. (test: `proofs/T-005.py`)
- **T-006** `src/humanize/time.py` `_suitable_minimum_unit`: Returns `min_unit` instead of the found larger non-suppressed `unit` when min_unit is suppressed. (test: `proofs/T-006.py`)
- **T-007** `src/humanize/time.py` `_convert_aware_datetime`: Condition is inverted: non-aware values (int/float/timedelta/naive) are passed through .timestamp(), so naturaltime fails for numbers/timedeltas, and aware datetimes are left aware. (test: `proofs/T-007.py`)
- **T-008** `src/humanize/number.py` `metric`: For very large/small values the exponent-bucket handling indexes past the prefix strings instead of falling back to scientific(). (test: `proofs/T-008.py`)
- **T-009** `src/humanize/number.py` `intword`: Threshold uses <= powers[0], so exactly 1000 is not converted to words (1001 is). (test: `proofs/T-009.py`)
- **T-010** `src/humanize/i18n.py` `activate`: Condition `locale is None and locale.startswith('en')` should be `or`; activate(None) calls .startswith on None. (test: `proofs/T-010.py`)
- **T-011** `src/humanize/i18n.py` `_get_default_locale_path`: Inverted condition `if package: return None`, so the bundled locale folder is never found and activate(locale) raises. (test: `proofs/T-011.py`)
- **T-012** `src/humanize/time.py` `naturaldelta`: Early-branch condition `days <= 1` should be `days < 1`, so deltas of one day or more are rendered by the seconds/hours branch, ignoring the day. (test: `proofs/T-012.py`)
- **T-013** `src/humanize/time.py` `naturaldate`: Year-appending condition is inverted: year added for near dates, omitted for far dates. (test: `proofs/T-013.py`)
- **T-014** `src/humanize/number.py` `scientific`: Default precision is 3 but docstring examples show 2 decimals. (test: `proofs/T-014.py`)
- **T-015** `src/humanize/time.py` `_rounding_by_fmt`: Returns the formatted string `result` instead of the computed int/float `value`. (test: `proofs/T-015.py`)

## Rejected (0)


## Unproven (0)

