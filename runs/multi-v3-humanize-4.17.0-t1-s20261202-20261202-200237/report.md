# Bug report: multi-v3-humanize-4.17.0-t1-s20261202-20261202-200237

## Proven (15)

- **T-001** `src/humanize/number.py` `intcomma`: String values that are finite return _format_not_finite (inverted isfinite check) (test: `proofs/T-001.py`)
- **T-002** `src/humanize/number.py` `intword`: Values below 1000 are not returned as-is (test: `proofs/T-002.py`)
- **T-003** `src/humanize/number.py` `fractional`: Whole part 0 should give plain fraction (test: `proofs/T-003.py`)
- **T-004** `src/humanize/number.py` `clamp`: Inverted callable check: callable format raises ValueError (test: `proofs/T-004.py`)
- **T-005** `src/humanize/number.py` `metric`: exponent > 3 should be >= 3, so 1000-9999 get no 'k' prefix (test: `proofs/T-005.py`)
- **T-006** `src/humanize/lists.py` `natural_list`: Two-item case uses item_list[1] twice (test: `proofs/T-006.py`)
- **T-007** `src/humanize/number.py` `_format_not_finite`: Condition inverted: +inf returns '-Inf' (test: `proofs/T-007.py`)
- **T-008** `src/humanize/time.py` `_suitable_minimum_unit`: Returns undefined `msg` instead of min_unit when not suppressed -> UnboundLocalError; breaks precisedelta. (test: `proofs/T-008.py`)
- **T-009** `src/humanize/time.py` `_convert_aware_datetime`: `or value.tzinfo` accesses tzinfo on int/float/timedelta -> AttributeError. (test: `proofs/T-009.py`)
- **T-010** `src/humanize/i18n.py` `activate`: Inverted condition: translation loaded only if already cached, so first activation raises KeyError. (test: `proofs/T-010.py`)
- **T-011** `src/humanize/time.py` `naturaldate`: Year is never appended; delta computed but unused. (test: `proofs/T-011.py`)
- **T-012** `src/humanize/filesize.py` `naturalsize`: Rounding carry check uses > base instead of >= (test: `proofs/T-012.py`)
- **T-013** `src/humanize/time.py` `_rounding_by_fmt`: Returns `format` string instead of rounded numeric `value`. (test: `proofs/T-013.py`)
- **T-014** `src/humanize/time.py` `_suppress_lower_units`: Returns min_unit instead of the extended suppress set. (test: `proofs/T-014.py`)
- **T-015** `src/humanize/time.py` `naturaldelta`: `3600 < delta.seconds` should be `<=`; exactly one hour falls through to the years branch. (test: `proofs/T-015.py`)

## Rejected (0)


## Unproven (1)

- **T-016** `src/humanize/time.py` `naturaldelta`: Final years uses round(days/365) instead of floor, overstating years. (prover could not prove it)
