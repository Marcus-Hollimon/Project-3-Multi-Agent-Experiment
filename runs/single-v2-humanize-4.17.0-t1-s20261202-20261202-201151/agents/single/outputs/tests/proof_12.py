from humanize.time import _suppress_lower_units, Unit
def test_x():
    # docstring example
    r = _suppress_lower_units(Unit.SECONDS, [Unit.DAYS])
    assert [x.name for x in sorted(r)] == ["MICROSECONDS", "MILLISECONDS", "DAYS"]
