# Bug report: multi-v2-generalist-humanize-4.17.0-t1-s20261129-20261129-194822

## Proven (15)

- **T-001** `src/humanize/number.py` `intcomma`: Returns the unformatted input value instead of the formatted result string. (test: `proofs/T-001.py`)
- **T-002** `src/humanize/filesize.py` `naturalsize`: Rounding-carry condition is negated (`if not ...`), so exp is incremented in the normal case, giving wrong units/0.0 values and IndexError for huge values. (test: `proofs/T-002.py`)
- **T-003** `src/humanize/time.py` `_suppress_lower_units`: Returns loop variable `unit` instead of the extended suppress set; breaks every precisedelta call. (breaks precisedelta; documented precisedelta example fails) (test: `proofs/T-003.py`)
- **T-004** `src/humanize/number.py` `metric`: No scientific() fallback for huge/tiny values; raises IndexError. (test: `proofs/T-004.py`)
- **T-005** `src/humanize/number.py` `fractional`: Branches inverted: mixed numbers drop the whole part, and values <1 get a leading '0 '. (test: `proofs/T-005.py`)
- **T-006** `src/humanize/number.py` `scientific`: Default precision is 3 instead of 2. (test: `proofs/T-006.py`)
- **T-007** `src/humanize/number.py` `intword`: Threshold uses <= so exactly 1000 is not converted. (test: `proofs/T-007.py`)
- **T-008** `src/humanize/time.py` `naturaldelta`: `days <= 1` instead of `days < 1` sends exactly 1 day (+hours) into the sub-day branch: 1 day gives 'a moment', 1 day 2h gives '2 hours'. (test: `proofs/T-008.py`)
- **T-009** `src/humanize/time.py` `_convert_aware_datetime`: Condition inverted: converts naive datetimes/floats/timedeltas via .timestamp() (crash) and leaves aware datetimes unconverted. (test: `proofs/T-009.py`)
- **T-010** `src/humanize/time.py` `naturaldate`: Condition inverted: appends year for dates within ~5 months, omits it for far dates. (test: `proofs/T-010.py`)
- **T-011** `src/humanize/i18n.py` `activate`: Condition `locale is None and locale.startswith('en')` should be `or`; activate(None) raises AttributeError, activate('en_US') tries to load translation. (test: `proofs/T-011.py`)
- **T-012** `src/humanize/i18n.py` `_get_default_locale_path`: `if package: return None` inverted (should be `if not package`); default locale path never found, so activate('fr_FR') without path always raises. (test: `proofs/T-012.py`)
- **T-013** `src/humanize/time.py` `_suitable_minimum_unit`: Returns min_unit instead of the found greater unit when min unit is suppressed. (test: `proofs/T-013.py`)
- **T-014** `src/humanize/time.py` `_rounding_by_fmt`: Returns the formatted string `result` instead of the numeric value. (test: `proofs/T-014.py`)
- **T-015** `src/humanize/time.py` `precisedelta`: Promotion of seconds to minutes uses `secs > 60` instead of `>= 60`, so 60 seconds remain as 60 seconds. (test: `proofs/T-015.py`)

## Rejected (0)


## Unproven (2)

- **T-016** `src/humanize/lists.py` `natural_list`: Empty input returns a single space instead of empty string. (prover could not prove it)
- **T-017** `src/humanize/time.py` `naturaldelta`: Final year computation uses round(days/365) instead of floor; 2 years 200 days -> '3 years'? (900 days gives 2 years via round of 2.47). Low confidence. (prover could not prove it)
