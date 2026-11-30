# Bug report: multi-v2-no-skeptic-humanize-4.17.0-t1-s20261129-20261129-193716

## Proven (17)

- **T-001** `src/humanize/number.py` `intcomma`: Returns the original `value` instead of the formatted `result`, so no commas are inserted. (test: `proofs/T-001.py`)
- **T-002** `src/humanize/filesize.py` `naturalsize`: The rounding-carry condition is inverted (`if not (...)`: exp += 1), so exp is bumped in the normal case. Output goes up one unit with the wrong magnitude, and the suffix index overflows for huge values. (test: `proofs/T-002.py`)
- **T-003** `src/humanize/number.py` `fractional`: When the whole part is nonzero the whole number is dropped from the mixed fraction. The negative branch also drops the sign (abs(numerator)). (test: `proofs/T-003.py`)
- **T-004** `src/humanize/time.py` `_suppress_lower_units`: Returns loop variable `unit` instead of the `suppress` set. (test: `proofs/T-004.py`)
- **T-005** `src/humanize/time.py` `_convert_aware_datetime`: Condition wrong: converts only non-aware/non-datetime values via .timestamp(), so timedelta/float crash. (test: `proofs/T-005.py`)
- **T-006** `src/humanize/time.py` `naturaldate`: The threshold test is inverted: dates less than ~five months away get the year appended and dates farther away do not. (test: `proofs/T-006.py`)
- **T-007** `src/humanize/number.py` `intword`: `value <= powers[0]` treats exactly 1000 as below the thousand threshold; it should be `<`. (test: `proofs/T-007.py`)
- **T-008** `src/humanize/time.py` `naturaldelta`: Condition `days <= 1` should be `days < 1`; an exact 1-day delta (seconds==0) falls into the sub-day branch and returns 'a moment' instead of 'a day'. (test: `proofs/T-008.py`)
- **T-009** `src/humanize/number.py` `metric`: The prefix lookup is not guarded for exponents of 30 or more, so large values raise IndexError instead of falling back to scientific(). (test: `proofs/T-009.py`)
- **T-010** `src/humanize/number.py` `metric`: Tiny values below the smallest prefix crash with IndexError instead of falling back to scientific(). (test: `proofs/T-010.py`)
- **T-011** `src/humanize/i18n.py` `activate`: Condition `locale is None and locale.startswith('en')` dereferences None; activate(None) crashes (and 'en' locales are not handled). (test: `proofs/T-011.py`)
- **T-012** `src/humanize/i18n.py` `_get_default_locale_path`: Inverted check `if package: return None` makes default locale path always None, so activate('fr_FR') without path raises FileNotFoundError even though package locale folder exists. (test: `proofs/T-012.py`)
- **T-013** `src/humanize/lists.py` `natural_list`: Empty input returns a single space rather than an empty string. (test: `proofs/T-013.py`)
- **T-014** `src/humanize/time.py` `_suitable_minimum_unit`: Returns min_unit instead of the found unit. (test: `proofs/T-014.py`)
- **T-015** `src/humanize/time.py` `_rounding_by_fmt`: Returns the formatted string `result` rather than the converted numeric `value`. (test: `proofs/T-015.py`)
- **T-016** `src/humanize/time.py` `precisedelta`: Carry check `secs > 60` should be `secs >= 60`; exactly 60 seconds is not promoted to a minute after rounding. (test: `proofs/T-016.py`)
- **T-017** `src/humanize/time.py` `naturaldelta`: Years computed by rounding days/365 instead of floor; 2 years 300 days shown as 3 years. (test: `proofs/T-017.py`)

## Rejected (0)


## Unproven (0)

