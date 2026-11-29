from humanize.time import _suitable_minimum_unit, Unit


def test_suppressed_min_unit_moves_up():
    # Docstring: "if suppressed, find a unit greater than the original one that is not suppressed"
    # doctest: _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS]).name -> 'DAYS'
    assert _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS]).name == "DAYS"
    assert _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS, Unit.DAYS]).name == "MONTHS"
