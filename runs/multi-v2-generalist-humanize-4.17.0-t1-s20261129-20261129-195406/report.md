# Bug report: multi-v2-generalist-humanize-4.17.0-t1-s20261129-20261129-195406

## Proven (15)

- **T-001** `src/humanize/filesize.py` `naturalsize`: Carry condition is inverted: exp is incremented whenever it should not be, so suffix is one too large; also IndexError at top of range. (test: `proofs/T-001.py`)
- **T-002** `src/humanize/number.py` `intcomma`: Returns the original value instead of the formatted result string. (test: `proofs/T-002.py`)
- **T-003** `src/humanize/number.py` `metric`: No fallback to scientific for huge/tiny values; IndexError instead. (test: `proofs/T-003.py`)
- **T-004** `src/humanize/number.py` `fractional`: Mixed fractions drop the whole part when whole_number is nonzero. (test: `proofs/T-004.py`)
- **T-005** `src/humanize/number.py` `scientific`: Default precision is 3 rather than 2, giving extra digit. (test: `proofs/T-005.py`)
- **T-007** `src/humanize/time.py` `_suppress_lower_units`: Returns last loop `unit` instead of the extended suppress set. (test: `proofs/T-007.py`)
- **T-008** `src/humanize/time.py` `_suitable_minimum_unit`: Returns min_unit instead of the found greater unit. (test: `proofs/T-008.py`)
- **T-009** `src/humanize/time.py` `_rounding_by_fmt`: Returns the string `result` instead of numeric `value`. (test: `proofs/T-009.py`)
- **T-010** `src/humanize/i18n.py` `activate`: `locale is None and locale.startswith('en')` raises AttributeError for None and never short-circuits for 'en*'. (test: `proofs/T-010.py`)
- **T-011** `src/humanize/i18n.py` `_get_default_locale_path`: Condition inverted: returns None when package is known, otherwise uses package (None) in files(). (test: `proofs/T-011.py`)
- **T-012** `src/humanize/time.py` `_convert_aware_datetime`: Condition inverted: naive datetimes/timedeltas hit .timestamp() (AttributeError for timedelta/numbers), aware ones not converted. (test: `proofs/T-012.py`)
- **T-013** `src/humanize/time.py` `naturaldate`: Condition inverted: adds year to near dates, omits it for dates >5 months away. (test: `proofs/T-013.py`)
- **T-014** `src/humanize/time.py` `naturaldelta`: `days <= 1` treats 1 day plus seconds as sub-day branch, so 'a day' branch never reached properly. (test: `proofs/T-014.py`)
- **T-015** `src/humanize/number.py` `intword`: Threshold uses <= so exactly 1000 is not converted to thousand. (test: `proofs/T-015.py`)
- **T-017** `src/humanize/time.py` `precisedelta`: Promotion check `secs > 60` should be >= 60. (test: `proofs/T-017.py`)

## Rejected (0)


## Unproven (2)

- **T-006** `src/humanize/lists.py` `natural_list`: Empty iterable returns a single space instead of empty string. (prover could not prove it)
- **T-016** `src/humanize/time.py` `naturaldelta`: Final years uses round(days/365) instead of floor. (prover could not prove it)
