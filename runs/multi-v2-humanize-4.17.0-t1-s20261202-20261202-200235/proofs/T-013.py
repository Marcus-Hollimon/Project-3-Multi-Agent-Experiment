from humanize.time import _suppress_lower_units, Unit


def test_suppress_lower_units_returns_set():
    # docstring: _suppress_lower_units(Unit.SECONDS, [Unit.DAYS]) names
    # MICROSECONDS, MILLISECONDS, DAYS; annotated return type is set[Unit]
    r = _suppress_lower_units(Unit.SECONDS, [Unit.DAYS])
    assert isinstance(r, set)
    assert r == {Unit.MICROSECONDS, Unit.MILLISECONDS, Unit.DAYS}
