from humanize.time import _suitable_minimum_unit, Unit


def test_suppressed_min_unit_replaced_by_greater_unit():
    # docstring: _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS]).name -> 'DAYS'
    assert _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS]).name == "DAYS"


def test_two_suppressed():
    # docstring: (Unit.HOURS, [Unit.HOURS, Unit.DAYS]) -> 'MONTHS'
    assert _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS, Unit.DAYS]).name == "MONTHS"
