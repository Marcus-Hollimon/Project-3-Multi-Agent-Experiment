# Bug report: multi-v3-humanize-4.17.0-t1-s20261202-20261202-200227

## Proven (15)

- **T-001** `src/humanize/number.py` `intcomma`: isfinite check inverted for string input: finite numeric strings return _format_not_finite result ('-Inf'). (test: `proofs/T-001.py`)
- **T-002** `src/humanize/lists.py` `natural_list`: Two-item case uses item_list[1] twice. (test: `proofs/T-002.py`)
- **T-003** `src/humanize/time.py` `_suitable_minimum_unit`: Returns undefined local `msg` instead of min_unit when not suppressed; precisedelta always crashes. (test: `proofs/T-003.py`)
- **T-004** `src/humanize/number.py` `clamp`: Callable check inverted: callable format raises ValueError. (test: `proofs/T-004.py`)
- **T-005** `src/humanize/number.py` `metric`: Threshold `exponent > 3` should be `>= 3`: values 1000-9999 get no 'k' prefix. (test: `proofs/T-005.py`)
- **T-006** `src/humanize/number.py` `intword`: No handling of values below 1000: bisect index becomes -1 and wrong unit is used. (test: `proofs/T-006.py`)
- **T-007** `src/humanize/number.py` `fractional`: Pure fractions get a leading '0 ' whole part; negative fraction with zero whole part also loses its sign. (test: `proofs/T-007.py`)
- **T-008** `src/humanize/time.py` `_convert_aware_datetime`: `or` instead of `and`: non-datetime values (int, timedelta) lack tzinfo, raising AttributeError; naturaltime crashes for numbers/timedeltas. (test: `proofs/T-008.py`)
- **T-009** `src/humanize/time.py` `naturaldate`: Computes delta but never appends year for dates >~5 months away; always returns naturalday(original). (test: `proofs/T-009.py`)
- **T-010** `src/humanize/number.py` `_format_not_finite`: Condition inverted: anything that is not -inf (including +inf) yields '-Inf'; '+Inf' branch unreachable. (test: `proofs/T-010.py`)
- **T-011** `src/humanize/i18n.py` `activate`: Inverted condition: translation loaded only if locale already cached; a new locale raises KeyError. (test: `proofs/T-011.py`)
- **T-012** `src/humanize/time.py` `naturaldelta`: `3600 < delta.seconds` excludes exactly 3600 s; no branch matches and it falls through to the years code. (test: `proofs/T-012.py`)
- **T-013** `src/humanize/time.py` `_suppress_lower_units`: Returns min_unit instead of the extended suppress set. (test: `proofs/T-013.py`)
- **T-014** `src/humanize/time.py` `_rounding_by_fmt`: Returns the format string instead of the rounded numeric value. (test: `proofs/T-014.py`)
- **T-015** `src/humanize/filesize.py` `naturalsize`: Rounding carry check uses `> base` instead of `>= base`, so '1000.0 kB' is emitted. (test: `proofs/T-015.py`)

## Rejected (0)


## Unproven (1)

- **T-016** `src/humanize/time.py` `naturaldelta`: For >=2 years, uses round(days/365) while earlier branches floor years; 2y300d reports 3 years. (prover could not prove it)
