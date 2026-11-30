import datetime as dt
import humanize
from humanize.time import _suppress_lower_units, Unit


def test_precisedelta_doc_example():
    # precisedelta docstring: delta = timedelta(seconds=3633, days=2, microseconds=123000)
    # precisedelta(delta) == "2 days, 1 hour and 33.12 seconds"
    delta = dt.timedelta(seconds=3633, days=2, microseconds=123000)
    assert humanize.precisedelta(delta) == "2 days, 1 hour and 33.12 seconds"


def test_suppress_lower_units_doc():
    # docstring: sorted(_suppress_lower_units(Unit.SECONDS, [Unit.DAYS])) names ->
    # ['MICROSECONDS', 'MILLISECONDS', 'DAYS']
    got = [x.name for x in sorted(_suppress_lower_units(Unit.SECONDS, [Unit.DAYS]))]
    assert got == ["MICROSECONDS", "MILLISECONDS", "DAYS"]
