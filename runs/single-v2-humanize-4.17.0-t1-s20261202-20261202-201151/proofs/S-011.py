from humanize.time import _suitable_minimum_unit, Unit
def test_x():
    # docstring: _suitable_minimum_unit(Unit.HOURS, []).name -> "HOURS"
    assert _suitable_minimum_unit(Unit.HOURS, []).name == "HOURS"
