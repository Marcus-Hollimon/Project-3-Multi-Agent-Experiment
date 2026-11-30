# Bug report: multi-v2-no-prover-humanize-4.17.0-t1-s20261129-20261129-200037

## Proven (0)


## Rejected (0)


## Unproven (14)

- **T-001** `src/humanize/number.py` `intcomma`: Returns the original value instead of the formatted result, so no commas added. (no-prover ablation: reported without a proof)
- **T-002** `src/humanize/filesize.py` `naturalsize`: Inverted step-up condition (`if not (...)`): exp is incremented in the normal case, giving wrong suffix; rounding carry not handled; IndexError at top end. (no-prover ablation: reported without a proof)
- **T-003** `src/humanize/number.py` `fractional`: Mixed fraction drops the whole part when whole number is nonzero. (no-prover ablation: reported without a proof)
- **T-004** `src/humanize/lists.py` `natural_list`: Empty input returns a single space instead of an empty string. (no-prover ablation: reported without a proof)
- **T-005** `src/humanize/time.py` `_suppress_lower_units`: Returns loop variable `unit` instead of the extended `suppress` set; precisedelta crashes on every input. (no-prover ablation: reported without a proof)
- **T-006** `src/humanize/time.py` `_convert_aware_datetime`: Inverted condition: calls .timestamp() on non-datetime values (ints, timedeltas), crashing naturaltime. (no-prover ablation: reported without a proof)
- **T-007** `src/humanize/number.py` `intword`: `value <= powers[0]` leaves exactly 1000 unconverted; should be `<`. (no-prover ablation: reported without a proof)
- **T-008** `src/humanize/i18n.py` `activate`: `locale is None and locale.startswith('en')` should be `or`; activate(None) raises. (no-prover ablation: reported without a proof)
- **T-009** `src/humanize/i18n.py` `_get_default_locale_path`: Inverted check `if package: return None`; default locale path never found. (no-prover ablation: reported without a proof)
- **T-010** `src/humanize/time.py` `_suitable_minimum_unit`: When min_unit is suppressed, returns min_unit instead of the found greater unit. (no-prover ablation: reported without a proof)
- **T-011** `src/humanize/time.py` `_rounding_by_fmt`: Returns formatted string `result` instead of numeric `value`; also breaks later numeric comparisons in precisedelta. (no-prover ablation: reported without a proof)
- **T-012** `src/humanize/time.py` `naturaldate`: Year-appending condition inverted: near dates get the year, far dates do not. (no-prover ablation: reported without a proof)
- **T-013** `src/humanize/time.py` `naturaldelta`: `days <= 1` should be `days < 1`; exactly 1 day (or 1 day + remainder) falls in sub-day branch. (no-prover ablation: reported without a proof)
- **T-014** `src/humanize/time.py` `precisedelta`: Seconds-to-minutes promotion uses `secs > 60` instead of `>= 60`; 60 rounded seconds not promoted. Only visible once other precisedelta crashes are fixed (reproduced with in-memory patches). (no-prover ablation: reported without a proof)
