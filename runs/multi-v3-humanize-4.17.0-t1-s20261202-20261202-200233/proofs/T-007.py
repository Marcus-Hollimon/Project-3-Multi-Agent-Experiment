from humanize import precisedelta
from humanize.time import Unit, _suitable_minimum_unit


def test_suitable_minimum_unit_not_suppressed():
    # docstring: _suitable_minimum_unit(Unit.HOURS, []).name -> 'HOURS'
    assert _suitable_minimum_unit(Unit.HOURS, []).name == "HOURS"


def test_precisedelta_90():
    # precisedelta docs: 90 seconds -> minutes and seconds
    assert precisedelta(90) == "1 minute and 30 seconds"
