from humanize.time import _suitable_minimum_unit, Unit
import humanize, datetime

def test_suitable_unit_not_suppressed():
    # docstring: _suitable_minimum_unit(Unit.HOURS, []).name -> 'HOURS'
    assert _suitable_minimum_unit(Unit.HOURS, []).name == "HOURS"

def test_precisedelta_basic():
    # precisedelta docs: 90 seconds -> minutes and seconds
    assert humanize.precisedelta(datetime.timedelta(seconds=90)) == "1 minute and 30 seconds"
