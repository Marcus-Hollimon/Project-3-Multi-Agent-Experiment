from humanize.time import _suitable_minimum_unit, Unit


def test_suppressed_min_unit_replaced():
    # docstring: _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS]).name -> 'DAYS'
    assert _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS]).name == "DAYS"


def test_suppressed_min_unit_replaced_skip():
    # docstring: ([HOURS, DAYS]) -> 'MONTHS'
    assert _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS, Unit.DAYS]).name == "MONTHS"
