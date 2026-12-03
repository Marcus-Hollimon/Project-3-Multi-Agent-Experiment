# Bug report: multi-v2-humanize-4.17.0-t1-s20261202-20261202-200229

## Proven (17)

- **T-001** `src/humanize/number.py` `intcomma`: For string input, the finiteness check is inverted, so every finite string returns _format_not_finite output. (test: `proofs/T-001.py`)
- **T-002** `src/humanize/lists.py` `natural_list`: Two-item case uses item_list[1] for both items. (test: `proofs/T-002.py`)
- **T-003** `src/humanize/number.py` `intword`: Values below 1000 lack the early return; bisect gives index -1 so powers[-1] (googol) is used. (test: `proofs/T-003.py`)
- **T-004** `src/humanize/number.py` `metric`: Kilo prefix threshold uses 'exponent > 3' instead of '>= 3', so values 1000..9999 get no prefix. (test: `proofs/T-004.py`)
- **T-005** `src/humanize/filesize.py` `naturalsize`: Rounding carry check uses '> base' instead of '>= base', so mantissas rounding to exactly 1000 are not stepped up to the next suffix. (test: `proofs/T-005.py`)
- **T-006** `src/humanize/number.py` `clamp`: Inverted callable check: callable formats raise ValueError, non-callables would be called. (test: `proofs/T-006.py`)
- **T-007** `src/humanize/number.py` `_format_not_finite`: Condition inverted: `not (isinf and value<0)` returns '-Inf' for +inf, so '+Inf' branch is unreachable. (test: `proofs/T-007.py`)
- **T-008** `src/humanize/number.py` `fractional`: Whole part 0 is always printed and sign is lost for |x|<1, so 0.3 gives '0 3/10' and -0.3 loses its sign. (test: `proofs/T-008.py`)
- **T-009** `src/humanize/time.py` `_convert_aware_datetime`: Condition `isinstance(value, datetime) or value.tzinfo is not None` accesses .tzinfo on non-datetimes (ints/floats/timedelta) and converts every datetime; should only convert values whose tzinfo is not None. (test: `proofs/T-009.py`)
- **T-010** `src/humanize/time.py` `_suitable_minimum_unit`: Returns `msg` (unbound) instead of `min_unit` when min unit is not suppressed; precisedelta always crashes. (test: `proofs/T-010.py`)
- **T-011** `src/humanize/i18n.py` `activate`: Inverted condition `if not (locale not in _TRANSLATIONS)` loads translation only if already cached, so new locales are never loaded. (test: `proofs/T-011.py`)
- **T-012** `src/humanize/time.py` `naturaldate`: The computed delta is never compared to a ~five month threshold; naturaldate always returns naturalday(original_value) without a year. (test: `proofs/T-012.py`)
- **T-013** `src/humanize/time.py` `naturaldelta`: Hour branch uses `3600 < delta.seconds` instead of `<=`, so exactly 3600 seconds matches no branch (minutes branch ends at <3600) and falls through to the years fallback. (test: `proofs/T-013.py`)
- **T-014** `src/humanize/time.py` `_suppress_lower_units`: Returns min_unit rather than the extended suppress set. (test: `proofs/T-014.py`)
- **T-015** `src/humanize/time.py` `_rounding_by_fmt`: Returns `format` string instead of the rounded numeric value. (test: `proofs/T-015.py`)
- **T-016** `src/humanize/time.py` `precisedelta`: With a single text unit, head is empty and result becomes ' and X' style via '%s and %s'; no single-element branch.
- **T-017** `src/humanize/time.py` `Unit.__lt__`: Returns `other` instead of NotImplemented for mismatched types. (test: `proofs/T-017.py`)

## Rejected (0)


## Unproven (0)

