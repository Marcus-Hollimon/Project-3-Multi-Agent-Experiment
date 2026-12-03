# Bug report: multi-v2-humanize-4.17.0-t1-s20261202-20261202-200235

## Proven (14)

- **T-001** `src/humanize/number.py` `intword`: Values below 1000 not guarded; bisect index -1 picks googol power, result is '1.0 thousand'. (test: `proofs/T-001.py`)
- **T-002** `src/humanize/number.py` `intcomma`: isfinite check inverted for string input; finite strings return not-finite text. (test: `proofs/T-002.py`)
- **T-003** `src/humanize/lists.py` `natural_list`: Two-item case uses item_list[1] twice. (test: `proofs/T-003.py`)
- **T-004** `src/humanize/number.py` `clamp`: Callable check inverted; callable formats raise ValueError. (test: `proofs/T-004.py`)
- **T-005** `src/humanize/number.py` `metric`: Prefix check uses exponent > 3 instead of >= 3; no 'k' for 1000..9999. (test: `proofs/T-005.py`)
- **T-006** `src/humanize/time.py` `_suitable_minimum_unit`: Returns undefined `msg` instead of min_unit when not suppressed; every default precisedelta call crashes. (test: `proofs/T-006.py`)
- **T-007** `src/humanize/number.py` `fractional`: Zero whole part emits '0 3/10' instead of bare fraction (negative sign also lost). (test: `proofs/T-007.py`)
- **T-009** `src/humanize/i18n.py` `activate`: Inverted condition: new locales never loaded; KeyError on first activation. (test: `proofs/T-009.py`)
- **T-010** `src/humanize/filesize.py` `naturalsize`: Rounding carry check uses > base instead of >=; 1000.0 not stepped to next suffix. (test: `proofs/T-010.py`)
- **T-011** `src/humanize/time.py` `naturaldelta`: `3600 < delta.seconds` should be `<=`; exactly 3600s falls through to the years branch. (test: `proofs/T-011.py`)
- **T-012** `src/humanize/time.py` `naturaldate`: Computed delta unused; never appends year for dates >~5 months away. (test: `proofs/T-012.py`)
- **T-013** `src/humanize/time.py` `_suppress_lower_units`: Returns min_unit instead of the extended suppress set; precisedelta(suppress=...) raises TypeError. (test: `proofs/T-013.py`)
- **T-014** `src/humanize/time.py` `_rounding_by_fmt`: Returns the format string instead of the rounded value. (test: `proofs/T-014.py`)
- **T-015** `src/humanize/number.py` `_format_not_finite`: Inverted condition: +inf returns '-Inf', -inf returns ''; '+Inf' branch unreachable. (test: `proofs/T-015.py`)

## Rejected (0)


## Unproven (2)

- **T-008** `src/humanize/time.py` `_convert_aware_datetime`: 'or' instead of 'and': non-datetime values (int/timedelta) hit value.tzinfo -> AttributeError; naturaltime fails for numbers and timedeltas. (harness error: FileNotFoundError(2, 'The system cannot find the path specified', None, 3, None))
- **T-016** `src/humanize/time.py` `precisedelta`: Single-component result: head from texts[:-1] is empty, giving ' and X' via '%s and %s'. Currently masked by the helper crashes (not directly reproducible). (prover could not prove it)
