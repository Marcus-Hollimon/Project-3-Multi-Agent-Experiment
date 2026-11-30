from humanize.time import _suitable_minimum_unit, Unit


def test_suitable_minimum_unit_replaces_suppressed():
    # docstring: "_suitable_minimum_unit(Unit.HOURS, [Unit.HOURS]).name -> 'DAYS'"
    assert _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS]).name == "DAYS"
    # docstring: suppressing HOURS and DAYS -> 'MONTHS'
    assert _suitable_minimum_unit(Unit.HOURS, [Unit.HOURS, Unit.DAYS]).name == "MONTHS"
