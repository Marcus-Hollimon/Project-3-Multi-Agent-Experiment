from humanize.time import _suppress_lower_units, Unit
def test_p():
    # docstring: sorted names -> [MICROSECONDS, MILLISECONDS, DAYS]
    assert [x.name for x in sorted(_suppress_lower_units(Unit.SECONDS, [Unit.DAYS]))] == ["MICROSECONDS", "MILLISECONDS", "DAYS"]
