# Bug report: multi-v2-humanize-4.17.0-t1-s20261129-20261129-132505

## Proven (8)

- **T-001** `src/humanize/filesize.py` `naturalsize`: The suffix step-up condition is inverted (`if not (...)`), so exp is incremented in almost every case, giving a unit too large (or IndexError at the top of the range). (test: `proofs/T-001.py`)
- **T-002** `src/humanize/number.py` `intcomma`: Returns the original value rather than the formatted result, so no commas are inserted (and non-str returned). (test: `proofs/T-002.py`)
- **T-003** `src/humanize/lists.py` `natural_list`: Empty input returns a single space string instead of an empty string. (test: `proofs/T-003.py`)
- **T-004** `src/humanize/number.py` `fractional`: When whole part is nonzero the mixed fraction drops the whole part. (test: `proofs/T-004.py`)
- **T-005** `src/humanize/number.py` `intword`: Threshold uses <= powers[0], so exactly 1000 is not converted to thousand. (test: `proofs/T-005.py`)
- **T-006** `src/humanize/time.py` `_suppress_lower_units`: Returns the loop variable `unit` instead of the extended `suppress` set, so precisedelta always crashes. (test: `proofs/T-006.py`)
- **T-007** `src/humanize/time.py` `_convert_aware_datetime`: Condition inverted: converts naive datetimes and non-datetimes (timedelta, floats, which lack .timestamp()) and passes aware datetimes through unconverted. (test: `proofs/T-007.py`)
- **T-008** `src/humanize/time.py` `naturaldate`: Threshold comparison is inverted: dates within ~5 months get the year appended, dates farther away do not. (test: `proofs/T-008.py`)

## Rejected (3)

- **T-009** `src/humanize/time.py` `naturaldelta`: Condition `days <= 1` lets exactly 1 day (with 0 seconds) enter the sub-day branch, returning 'a moment' instead of 'a day'. (test: `proofs/T-009.py`) (skeptic produced no valid verdict)
- **T-010** `src/humanize/i18n.py` `activate`: `and` should be `or`: activate(None) raises AttributeError and 'en_*' locales are not treated as no-translation. (test: `proofs/T-010.py`) (skeptic produced no valid verdict)
- **T-011** `src/humanize/i18n.py` `_get_default_locale_path`: Inverted check: returns None when a package exists, so default locale path never found. (test: `proofs/T-011.py`) (skeptic produced no valid verdict)

## Unproven (6)

- **T-012** `src/humanize/number.py` `metric`: metric() raises IndexError for values beyond the prefix range instead of falling back to scientific() (prover produced no valid proof.json)
- **T-013** `src/humanize/number.py` `scientific`: Default precision is 3 rather than 2. (prover produced no valid proof.json)
- **T-014** `src/humanize/time.py` `_suitable_minimum_unit`: When min_unit is suppressed it returns min_unit instead of the found greater unfsuppressed `unit`. (prover produced no valid proof.json)
- **T-015** `src/humanize/time.py` `_rounding_by_fmt`: Returns the formatted string `result` instead of the converted int/float `value`. (prover produced no valid proof.json)
- **T-016** `src/humanize/time.py` `precisedelta`: Carry check uses `secs > 60` rather than `>= 60`, so exactly 60 seconds after rounding is not promoted to a minute. (prover produced no valid proof.json)
- **T-017** `src/humanize/time.py` `Unit.__lt__`: Returns `other` instead of NotImplemented for foreign types. (prover produced no valid proof.json)
