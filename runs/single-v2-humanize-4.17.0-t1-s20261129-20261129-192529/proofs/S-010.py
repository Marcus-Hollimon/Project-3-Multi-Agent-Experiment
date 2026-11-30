from humanize.time import _suppress_lower_units, Unit
def test_p():
    # docstring: returns set of suppressed units
    r = _suppress_lower_units(Unit.SECONDS, [Unit.DAYS])
    assert sorted(x.name for x in r) == sorted(["MICROSECONDS","MILLISECONDS","DAYS"])
