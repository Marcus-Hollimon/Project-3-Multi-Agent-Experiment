# Bug report: single-v2-humanize-4.17.0-t1-s20261202-20261202-201148

## Proven (16)

- **S-001** `src/humanize/lists.py` `natural_list`: docstring example (test: `proofs/S-001.py`)
- **S-002** `src/humanize/filesize.py` `naturalsize`: Rounding carry check uses > instead of >=; mantissa rounds to 1000.0 kB (test: `proofs/S-002.py`)
- **S-003** `src/humanize/number.py` `_format_not_finite`: Inverted condition makes +inf return -Inf (test: `proofs/S-003.py`)
- **S-004** `src/humanize/number.py` `intcomma`: docstring: intcomma('1000') -> '1,000'; isfinite check inverted (test: `proofs/S-004.py`)
- **S-005** `src/humanize/number.py` `intword`: docstring: intword('100') -> '100'; missing value<1000 guard (test: `proofs/S-005.py`)
- **S-006** `src/humanize/number.py` `fractional`: docstring: fractional(0.3) -> '3/10' (test: `proofs/S-006.py`)
- **S-007** `src/humanize/number.py` `clamp`: docstring example; callable check inverted (test: `proofs/S-007.py`)
- **S-008** `src/humanize/number.py` `metric`: docstring example; exponent > 3 should be >= 3 (test: `proofs/S-008.py`)
- **S-009** `src/humanize/i18n.py` `activate`: inverted membership check never loads new translation (test: `proofs/S-009.py`)
- **S-010** `src/humanize/time.py` `naturaldelta`: 3600 < seconds should be <= (test: `proofs/S-010.py`)
- **S-011** `src/humanize/time.py` `naturaldate`: docstring: append year for dates >~5 months away (test: `proofs/S-011.py`)
- **S-012** `src/humanize/time.py` `_convert_aware_datetime`: docs: naturaltime accepts int/float (test: `proofs/S-012.py`)
- **S-013** `src/humanize/time.py` `_suitable_minimum_unit`: docstring example; returns msg (test: `proofs/S-013.py`)
- **S-014** `src/humanize/time.py` `_suppress_lower_units`: docstring example (test: `proofs/S-014.py`)
- **S-015** `src/humanize/time.py` `_rounding_by_fmt`: docstring example; returns format instead of value (test: `proofs/S-015.py`)
- **S-016** `src/humanize/time.py` `precisedelta`: docstring example; single text gets empty head (other helpers patched in test) (test: `proofs/S-016.py`)

## Rejected (0)


## Unproven (0)

