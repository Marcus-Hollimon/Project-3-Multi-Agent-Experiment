# Bug report: multi-v3-humanize-4.17.0-t1-s20261202-20261202-200233

## Proven (14)

- **T-001** `src/humanize/number.py` `_format_not_finite`: _format_not_finite has inverted checks: finite values return '-Inf' (e.g. intcomma('1000')), +inf returns '-Inf', -inf returns '' (test: `proofs/T-001.py`)
- **T-002** `src/humanize/lists.py` `natural_list`: two-item list uses item 1 twice (test: `proofs/T-002.py`)
- **T-003** `src/humanize/number.py` `clamp`: callable format rejected: check inverted (test: `proofs/T-003.py`)
- **T-004** `src/humanize/number.py` `metric`: kilo prefix not applied for exponent 3 (> vs >=) (test: `proofs/T-004.py`)
- **T-005** `src/humanize/number.py` `fractional`: Zero whole part printed as '0 3/10' instead of '3/10'; negative proper fraction loses its sign (test: `proofs/T-005.py`)
- **T-006** `src/humanize/number.py` `intword`: Values below 1000 not returned unchanged; bisect index -1 picks googol/thousand (test: `proofs/T-006.py`)
- **T-007** `src/humanize/time.py` `_suitable_minimum_unit`: Returns undefined `msg` instead of `min_unit` when not suppressed -> UnboundLocalError; breaks precisedelta. (test: `proofs/T-007.py`)
- **T-008** `src/humanize/time.py` `_convert_aware_datetime`: Missing guard: non-datetime values (int, timedelta) hit `value.tzinfo` and raise AttributeError. (test: `proofs/T-008.py`)
- **T-009** `src/humanize/i18n.py` `activate`: Inverted condition `not (locale not in _TRANSLATIONS)`: translation only loaded if already cached, so first activation raises KeyError. (test: `proofs/T-009.py`)
- **T-010** `src/humanize/time.py` `naturaldate`: Computes delta but returns naturalday(original_value) without ever appending the year for far dates. (test: `proofs/T-010.py`)
- **T-011** `src/humanize/time.py` `naturaldelta`: `3600 < delta.seconds` should be `<=`; exactly one hour falls through all branches to the years code. (test: `proofs/T-011.py`)
- **T-012** `src/humanize/filesize.py` `naturalsize`: rounding carry check uses > base instead of >= (test: `proofs/T-012.py`)
- **T-013** `src/humanize/time.py` `_rounding_by_fmt`: Returns `format` string instead of rounded `value`. (test: `proofs/T-013.py`)
- **T-014** `src/humanize/time.py` `_suppress_lower_units`: Returns min_unit instead of the extended suppress set. (test: `proofs/T-014.py`)

## Rejected (0)


## Unproven (0)

