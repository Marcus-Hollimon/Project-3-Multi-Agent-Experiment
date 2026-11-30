# Bug report: multi-v2-generalist-humanize-4.17.0-t1-s20261129-20261129-194309

## Proven (15)

- **T-001** `src/humanize/number.py` `intcomma`: Returns the original value instead of formatted result string. (test: `proofs/T-001.py`)
- **T-002** `src/humanize/filesize.py` `naturalsize`: Condition for stepping up the suffix is inverted, so exp is incremented normally; wrong unit and tiny value. Also: naturalsize(3000, False, True) -> '0.0M' (test: `proofs/T-002.py`)
- **T-003** `src/humanize/time.py` `_suppress_lower_units`: Returns the loop variable `unit` instead of the `suppress` set; precisedelta crashes for any input. (test: `proofs/T-003.py`)
- **T-004** `src/humanize/time.py` `_convert_aware_datetime`: Inverted condition: non-aware values (floats, timedeltas, naive datetimes) get .timestamp() called, crashing; aware datetimes are passed through unconverted. Also: naturaltime(dt.timedelta(seconds=30)) -> AttributeError: 'datetime.timedelta' object has no attribute 'timestamp' (test: `proofs/T-004.py`)
- **T-005** `src/humanize/number.py` `fractional`: Mixed fraction branch is inverted: whole part dropped when nonzero, and for zero whole part prints '0 3/10'. Also: fractional(-0.3) -> '0 3/10' (test: `proofs/T-005.py`)
- **T-006** `src/humanize/i18n.py` `activate`: `locale is None and locale.startswith('en')` should be `or`: activate(None) raises AttributeError, and 'en_GB' isn't treated as no-translation. (test: `proofs/T-006.py`)
- **T-007** `src/humanize/i18n.py` `_get_default_locale_path`: Inverted check `if package: return None` — returns None when package is known, and otherwise calls files(None). (test: `proofs/T-007.py`)
- **T-008** `src/humanize/filesize.py` `naturalsize`: Huge values raise IndexError. (test: `proofs/T-008.py`)
- **T-009** `src/humanize/filesize.py` `naturalsize`: Rounding carry not handled (999999 -> 1000.0 kB, should step to MB) because inverted condition. (test: `proofs/T-009.py`)
- **T-010** `src/humanize/time.py` `naturaldate`: Inverted threshold: year appended for dates near today and omitted for far dates. (test: `proofs/T-010.py`)
- **T-011** `src/humanize/number.py` `intword`: Threshold uses <= so exactly 1000 isn't converted. (test: `proofs/T-011.py`)
- **T-012** `src/humanize/time.py` `naturaldelta`: Condition `days <= 1` instead of `days < 1` sends exactly one day into the sub-day branch; with seconds==0 it returns 'a moment'. (test: `proofs/T-012.py`)
- **T-013** `src/humanize/time.py` `_rounding_by_fmt`: Returns the formatted string `result` instead of the numeric `value` (int/float), contradicting docstring about returned type. (test: `proofs/T-013.py`)
- **T-014** `src/humanize/time.py` `_suitable_minimum_unit`: Returns min_unit instead of the found unrelated greater unit `unit`; docstring examples fail ('DAYS' expected). (test: `proofs/T-014.py`)
- **T-015** `src/humanize/lists.py` `natural_list`: Empty iterable returns a single space rather than empty string. (test: `proofs/T-015.py`)

## Rejected (0)


## Unproven (0)

