# Bug report: multi-v2-humanize-4.17.0-t1-s20261202-20261202-200225

## Proven (15)

- **T-001** `src/humanize/number.py` `intword`: No early return for values below 1000; bisect gives index -1 so powers[-1] is used and values under 1000 get scaled. (test: `proofs/T-001.py`)
- **T-002** `src/humanize/lists.py` `natural_list`: Two-item case uses item_list[1] twice instead of [0] and [1]. (test: `proofs/T-002.py`)
- **T-003** `src/humanize/number.py` `intcomma`: Condition inverted: finite string values return _format_not_finite instead of being formatted. (test: `proofs/T-003.py`)
- **T-004** `src/humanize/number.py` `clamp`: Callable check inverted: callable formats raise ValueError. (test: `proofs/T-004.py`)
- **T-005** `src/humanize/number.py` `metric`: Prefix selection uses exponent > 3 instead of >= 3, so values in [1e3,1e4) get no kilo prefix. (test: `proofs/T-005.py`)
- **T-006** `src/humanize/filesize.py` `naturalsize`: Rounding carry check uses > base instead of >=, so a mantissa rounding to exactly 1000.0 is not stepped up. (test: `proofs/T-006.py`)
- **T-007** `src/humanize/number.py` `_format_not_finite`: Inverted condition: any non-NaN value (including +inf) returns '-Inf'; the '+Inf' branch is unreachable. (test: `proofs/T-007.py`)
- **T-008** `src/humanize/number.py` `fractional`: Missing zero-whole-number case: fractions below 1 render with a leading '0 '. (test: `proofs/T-008.py`)
- **T-009** `src/humanize/time.py` `naturaldelta`: `if 3600 < delta.seconds` excludes exactly 3600 seconds (should be <=), so 3600s falls through all branches to the years computation. (test: `proofs/T-009.py`)
- **T-010** `src/humanize/time.py` `naturaldate`: The five-month threshold is missing: delta is computed but unused and naturalday(original_value) is returned, so far dates never get a year. (test: `proofs/T-010.py`)
- **T-011** `src/humanize/i18n.py` `activate`: Inverted condition: translation is loaded only if locale is already cached, so a new locale is never loaded. (test: `proofs/T-011.py`)
- **T-012** `src/humanize/time.py` `_convert_aware_datetime`: `or` instead of `and`: int/float values hit `.tzinfo`, and naive datetimes get converted. (test: `proofs/T-012.py`)
- **T-013** `src/humanize/time.py` `_suitable_minimum_unit`: Returns unbound `msg` instead of `min_unit` when not suppressed. (test: `proofs/T-013.py`)
- **T-014** `src/humanize/time.py` `_suppress_lower_units`: Returns `min_unit` instead of the extended `suppress` set. (test: `proofs/T-014.py`)
- **T-015** `src/humanize/time.py` `_rounding_by_fmt`: Returns `format` string instead of the rounded `value`. (test: `proofs/T-015.py`)

## Rejected (0)


## Unproven (1)

- **T-016** `src/humanize/time.py` `naturaldelta`: Final return uses round(delta.days/365) instead of floor; 1000 days -> '3 years' (weaker contract: only 'rounded to nearest unit') (prover could not prove it)
