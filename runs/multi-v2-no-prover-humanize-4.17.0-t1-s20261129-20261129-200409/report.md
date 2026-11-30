# Bug report: multi-v2-no-prover-humanize-4.17.0-t1-s20261129-20261129-200409

## Proven (0)


## Rejected (0)


## Unproven (16)

- **T-001** `src/humanize/filesize.py` `naturalsize`: Step-up condition inverted; every value >= base is scaled one unit too far (also GNU mode), and huge values raise IndexError instead of clamping to QB. (no-prover ablation: reported without a proof)
- **T-002** `src/humanize/number.py` `intcomma`: Returns the input value instead of the formatted result: no commas, non-str returned. (no-prover ablation: reported without a proof)
- **T-003** `src/humanize/number.py` `fractional`: Whole part dropped for mixed fractions; values <1 get a '0 ' prefix (branches swapped). (no-prover ablation: reported without a proof)
- **T-004** `src/humanize/number.py` `intword`: Threshold uses <= so exactly 1000 isn't converted. (no-prover ablation: reported without a proof)
- **T-005** `src/humanize/time.py` `_suppress_lower_units`: Returns loop variable `unit` instead of the `suppress` set, so every precisedelta call raises TypeError. (no-prover ablation: reported without a proof)
- **T-006** `src/humanize/time.py` `_convert_aware_datetime`: Condition inverted: ints/floats/timedeltas get .timestamp() called, so naturaltime on numbers/timedeltas crashes. (no-prover ablation: reported without a proof)
- **T-007** `src/humanize/i18n.py` `activate`: `locale is None and locale.startswith('en')` should be `or`; activate(None) raises AttributeError. (no-prover ablation: reported without a proof)
- **T-008** `src/humanize/time.py` `naturaldate`: Year-append condition inverted: near dates get a year, far dates don't. (no-prover ablation: reported without a proof)
- **T-009** `src/humanize/time.py` `naturaldelta`: `days <= 1` instead of `< 1`: exactly 1 day -> 'a moment', 1 day 5 hours -> '5 hours'. (no-prover ablation: reported without a proof)
- **T-010** `src/humanize/number.py` `metric`: No scientific() fallback beyond the SI prefix table; IndexError. (no-prover ablation: reported without a proof)
- **T-011** `src/humanize/lists.py` `natural_list`: Empty input returns ' ' rather than ''. (no-prover ablation: reported without a proof)
- **T-012** `src/humanize/time.py` `_suitable_minimum_unit`: Returns suppressed min_unit instead of the found replacement unit. (no-prover ablation: reported without a proof)
- **T-013** `src/humanize/time.py` `_rounding_by_fmt`: Returns formatted string instead of numeric value (breaks precisedelta comparisons). (no-prover ablation: reported without a proof)
- **T-014** `src/humanize/i18n.py` `_get_default_locale_path`: Inverted `if package: return None`; default locale path never found, activate('fr_FR') fails. (no-prover ablation: reported without a proof)
- **T-015** `src/humanize/time.py` `precisedelta`: `secs > 60` instead of `>= 60`; 60 seconds not promoted to minute (reproduced after patching other crashes). (no-prover ablation: reported without a proof)
- **T-016** `src/humanize/time.py` `naturaldelta`: Final years uses round(days/365) rather than floor, inconsistent with years computed earlier. (no-prover ablation: reported without a proof)
