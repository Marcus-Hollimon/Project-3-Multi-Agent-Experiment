import datetime as dt
import humanize
from humanize.time import _suitable_minimum_unit, Unit


def test_suitable_minimum_unit_not_suppressed():
    # docstring: _suitable_minimum_unit(Unit.HOURS, []).name -> 'HOURS'
    assert _suitable_minimum_unit(Unit.HOURS, []).name == "HOURS"


def test_precisedelta_seconds():
    # precisedelta of 5 seconds should be '5 seconds'
    assert humanize.precisedelta(dt.timedelta(seconds=5)) == "5 seconds"
