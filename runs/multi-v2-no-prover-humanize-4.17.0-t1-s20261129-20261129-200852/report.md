# Bug report: multi-v2-no-prover-humanize-4.17.0-t1-s20261129-20261129-200852

## Proven (0)


## Rejected (0)


## Unproven (17)

- **T-001** `src/humanize/filesize.py` `naturalsize`: Rounding-carry condition is inverted so exp is bumped for normal values: wrong unit/scale, IndexError for huge values. (no-prover ablation: reported without a proof)
- **T-002** `src/humanize/number.py` `intcomma`: Returns the raw input value instead of the formatted string. (no-prover ablation: reported without a proof)
- **T-003** `src/humanize/time.py` `_suppress_lower_units`: Returns loop variable `unit` instead of the extended `suppress` set, so every precisedelta call crashes. (no-prover ablation: reported without a proof)
- **T-004** `src/humanize/number.py` `fractional`: Mixed-fraction branches are wrong: nonzero whole part is dropped; zero whole part prints '0 n/d'. (no-prover ablation: reported without a proof)
- **T-005** `src/humanize/time.py` `naturaldate`: Year-append condition is inverted (`not (delta.days >= 5*365/12)`): near dates get a year, dates >5 months away do not. (no-prover ablation: reported without a proof)
- **T-006** `src/humanize/time.py` `naturaldelta`: `days <= 1` should be `days < 1`: 1 day (plus remainder) is handled by the sub-day branch, ignoring the day. (no-prover ablation: reported without a proof)
- **T-007** `src/humanize/time.py` `_convert_aware_datetime`: Condition inverted: ints/floats/timedeltas get .timestamp() called and crash. (no-prover ablation: reported without a proof)
- **T-008** `src/humanize/i18n.py` `activate`: `locale is None and locale.startswith('en')` should use `or`; None crashes. (no-prover ablation: reported without a proof)
- **T-009** `src/humanize/time.py` `_suitable_minimum_unit`: When min unit is suppressed, returns min_unit instead of the next greater non-suppressed unit. (no-prover ablation: reported without a proof)
- **T-010** `src/humanize/i18n.py` `_get_default_locale_path`: Inverted `if package: return None`; default locale path is never found. (no-prover ablation: reported without a proof)
- **T-011** `src/humanize/number.py` `metric`: Carry-absorption/fallback wrong: no scientific() fallback for huge/tiny values (also 1e-31), IndexError. (no-prover ablation: reported without a proof)
- **T-012** `src/humanize/lists.py` `natural_list`: Empty input returns a single space instead of an empty string. (no-prover ablation: reported without a proof)
- **T-013** `src/humanize/time.py` `_rounding_by_fmt`: Returns formatted string `result` instead of numeric `value`. (no-prover ablation: reported without a proof)
- **T-014** `src/humanize/time.py` `precisedelta`: Seconds promotion uses `secs > 60` instead of `>= 60`, so exactly 60 seconds is not carried to a minute (other units use >=). Masked currently by the _suppress_lower_units crash; confirmed by code inspection. (no-prover ablation: reported without a proof)
- **T-015** `src/humanize/number.py` `intword`: `value <= powers[0]` means exactly 1000 is not converted to 'thousand'. (no-prover ablation: reported without a proof)
- **T-016** `src/humanize/time.py` `naturaldelta`: Final year computation uses round(days/365) instead of floor, overstating years. (no-prover ablation: reported without a proof)
- **T-017** `src/humanize/time.py` `Unit.__lt__`: Returns `other` instead of NotImplemented for foreign types. (no-prover ablation: reported without a proof)
