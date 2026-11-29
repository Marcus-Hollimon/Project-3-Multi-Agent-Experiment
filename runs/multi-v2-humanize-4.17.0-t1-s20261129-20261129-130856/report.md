# Bug report: multi-v2-humanize-4.17.0-t1-s20261129-20261129-130856

## Proven (15)

- **T-001** `src/humanize/filesize.py` `naturalsize`: Inverted step-up condition: exp is incremented wrongly, giving wrong scale/suffix (and IndexError for huge values). (test: `proofs/T-001.py`)
- **T-002** `src/humanize/number.py` `intcomma`: Returns the input `value` rather than the formatted `result`, so no commas are added. (test: `proofs/T-002.py`)
- **T-003** `src/humanize/number.py` `fractional`: Branches swapped: nonzero whole part prints only the fraction, and zero whole part prints '0 n/d'. (test: `proofs/T-003.py`)
- **T-004** `src/humanize/time.py` `naturaldelta`: The sub-day branch uses `days <= 1` instead of `days < 1`, so deltas of one day or more are handled as if they were under a day. Only delta.seconds is used, and the whole days are dropped. Exactly 86400s gives 'a moment', 1 day + 1s gives 'a second', and 36h gives '12 hours'. The 'a day' branch below it is unreachable for days == 1. (test: `proofs/T-004.py`)
- **T-005** `src/humanize/time.py` `naturaldate`: Inverted condition: year appended to near dates, omitted for far dates. (test: `proofs/T-005.py`)
- **T-006** `src/humanize/time.py` `_convert_aware_datetime`: Condition inverted: .timestamp() is called on non-datetime or naive values, so numbers crash and aware datetimes are left unconverted. (test: `proofs/T-006.py`)
- **T-007** `src/humanize/time.py` `_suppress_lower_units`: Returns loop variable `unit` instead of the suppress set, so precisedelta crashes for any call. (test: `proofs/T-007.py`)
- **T-008** `src/humanize/i18n.py` `activate`: Condition `locale is None and locale.startswith('en')` dereferences None; activate(None) raises instead of deactivating. (test: `proofs/T-008.py`)
- **T-009** `src/humanize/i18n.py` `_get_default_locale_path`: Inverted check: returns None when a package exists, so default locale path never found; activate('fr_FR') without path raises. (test: `proofs/T-009.py`)
- **T-010** `src/humanize/number.py` `metric`: Too-large values are not routed to scientific(); IndexError instead. (test: `proofs/T-010.py`)
- **T-011** `src/humanize/time.py` `_suitable_minimum_unit`: Returns min_unit (the suppressed one) instead of the found greater unit. (test: `proofs/T-011.py`)
- **T-012** `src/humanize/time.py` `_rounding_by_fmt`: Returns the formatted string `result` instead of the converted numeric `value`. (test: `proofs/T-012.py`)
- **T-013** `src/humanize/number.py` `intword`: Boundary uses <= so exactly 1000 is returned unconverted; thousand is documented as a unit. (test: `proofs/T-013.py`)
- **T-014** `src/humanize/lists.py` `natural_list`: Empty input returns a single space instead of an empty string. (test: `proofs/T-014.py`)
- **T-015** `src/humanize/time.py` `Unit.__lt__`: Returns `other` instead of NotImplemented for mismatched types, so comparison with non-Unit yields a truthy object rather than TypeError. (test: `proofs/T-015.py`)

## Rejected (0)


## Unproven (0)

