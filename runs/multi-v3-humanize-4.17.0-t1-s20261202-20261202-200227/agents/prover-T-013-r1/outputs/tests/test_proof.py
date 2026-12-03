from humanize.time import Unit, _suppress_lower_units


def test_suppress_lower_units_returns_extended_set():
    # Docstring: "Extend suppressed units (if any) with all units lower than the
    # minimum unit." doctest -> ['MICROSECONDS', 'MILLISECONDS', 'DAYS']
    result = _suppress_lower_units(Unit.SECONDS, [Unit.DAYS])
    assert [x.name for x in sorted(result)] == ["MICROSECONDS", "MILLISECONDS", "DAYS"]
