from humanize.time import Unit, _suitable_minimum_unit


def test_suppressed_min_unit_replaced_by_greater():
    # docstring: _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS]).name -> 'DAYS'
    assert _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS]).name == "DAYS"


def test_suppressed_chain():
    # docstring: (Unit.HOURS, [HOURS, DAYS]) -> 'MONTHS'
    assert _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS, Unit.DAYS]).name == "MONTHS"
