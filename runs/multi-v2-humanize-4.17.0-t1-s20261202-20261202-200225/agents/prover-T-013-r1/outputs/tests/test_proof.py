import datetime as dt
import humanize


def test_precisedelta_one_second():
    # precisedelta docstring: default minimum_unit="seconds"; 1 second -> "1 second"
    assert humanize.precisedelta(dt.timedelta(seconds=1)) == "1 second"


def test_suitable_minimum_unit_not_suppressed():
    from humanize.time import _suitable_minimum_unit, Unit
    # docstring: "If not suppressed, return the same unit"
    assert _suitable_minimum_unit(Unit.HOURS, []) == Unit.HOURS
