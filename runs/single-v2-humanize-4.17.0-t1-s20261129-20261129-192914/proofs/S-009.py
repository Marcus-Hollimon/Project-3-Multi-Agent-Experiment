from humanize.time import _suitable_minimum_unit, Unit
def test_p():
    # docstring: _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS]).name -> "DAYS"
    assert _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS]).name == "DAYS"
