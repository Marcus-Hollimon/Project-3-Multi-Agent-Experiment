# Bug report: multi-v2-humanize-4.17.0-t1-s20261129-20261129-131713

## Proven (13)

- **T-001** `src/humanize/number.py` `intcomma`: Returns input `value` instead of formatted `result`; no commas, non-str. (test: `proofs/T-001.py`)
- **T-002** `src/humanize/filesize.py` `naturalsize`: Inverted rounding-carry condition (`if not (...)`) always bumps exp: wrong suffix/mantissa; huge values IndexError. (test: `proofs/T-002.py`)
- **T-003** `src/humanize/number.py` `fractional`: Branches swapped: nonzero whole part is dropped; zero whole part prints '0 3/10'; negative proper fraction loses sign. (test: `proofs/T-003.py`)
- **T-004** `src/humanize/number.py` `intword`: `value <= powers[0]` so exactly 1000 isn't converted. (test: `proofs/T-004.py`)
- **T-005** `src/humanize/number.py` `metric`: No fallback to scientific() for huge/tiny values; IndexError. (test: `proofs/T-005.py`)
- **T-006** `src/humanize/time.py` `naturaldelta`: `days <= 1` should be `days < 1`; one day + is treated as sub-day. (test: `proofs/T-006.py`)
- **T-007** `src/humanize/time.py` `naturaldate`: Threshold inverted: year appended for near dates, omitted for far dates. (test: `proofs/T-007.py`)
- **T-008** `src/humanize/time.py` `_suppress_lower_units`: Returns loop variable `unit` instead of `suppress` set; precisedelta crashes on every call. (test: `proofs/T-008.py`)
- **T-009** `src/humanize/i18n.py` `activate`: `locale is None and locale.startswith('en')` should be `or`; None raises AttributeError, 'en*' not short-circuited. (test: `proofs/T-009.py`)
- **T-010** `src/humanize/i18n.py` `_get_default_locale_path`: Inverted `if package: return None`; default locale path never found. (test: `proofs/T-010.py`)
- **T-011** `src/humanize/time.py` `_convert_aware_datetime`: Condition inverted: non-aware values (int/float/timedelta) get .timestamp() called. (test: `proofs/T-011.py`)
- **T-012** `src/humanize/time.py` `_suitable_minimum_unit`: When min_unit is suppressed returns min_unit instead of next greater unsuppressed unit. (test: `proofs/T-012.py`)
- **T-013** `src/humanize/time.py` `_rounding_by_fmt`: Returns formatted string `result` instead of converted int/float `value`. (test: `proofs/T-013.py`)

## Rejected (0)


## Unproven (3)

- **T-014** `src/humanize/time.py` `precisedelta`: `secs > 60` should be `>= 60`; 60 seconds after rounding not promoted to a minute (reproduced with other bugs patched in-memory). (prover could not prove it)
- **T-015** `src/humanize/number.py` `_format_not_finite`: -inf returns '' instead of '-Inf'. (prover could not prove it)
- **T-016** `src/humanize/lists.py` `natural_list`: Empty input returns ' ' instead of ''. (prover could not prove it)
