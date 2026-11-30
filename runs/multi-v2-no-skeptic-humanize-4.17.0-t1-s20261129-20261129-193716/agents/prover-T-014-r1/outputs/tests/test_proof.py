from humanize.time import Unit, _suitable_minimum_unit


def test_suppressed_min_unit_replaced_by_greater_unit():
    # docstring: _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS]).name -> 'DAYS'
    assert _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS]).name == "DAYS"


def test_two_suppressed():
    # docstring: _suitable_minimum_unit(Unit.HOURS, [HOURS, DAYS]).name -> 'MONTHS'
    assert _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS, Unit.DAYS]).name == "MONTHS"
