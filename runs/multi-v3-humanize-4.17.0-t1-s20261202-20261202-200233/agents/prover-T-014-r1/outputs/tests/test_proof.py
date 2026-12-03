from humanize.time import Unit, _suppress_lower_units


def test_suppress_lower_units_returns_extended_set():
    # docstring: _suppress_lower_units(Unit.SECONDS, [Unit.DAYS]) ->
    # ['MICROSECONDS', 'MILLISECONDS', 'DAYS']
    result = _suppress_lower_units(Unit.SECONDS, [Unit.DAYS])
    assert [x.name for x in sorted(result)] == ["MICROSECONDS", "MILLISECONDS", "DAYS"]
