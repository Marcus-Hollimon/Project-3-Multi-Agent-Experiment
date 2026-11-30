import datetime as dt
import humanize


def test_precisedelta_example():
    # precisedelta docstring: '2 days, 1 hour and 33.12 seconds'
    delta = dt.timedelta(seconds=3633, days=2, microseconds=123000)
    assert humanize.precisedelta(delta) == "2 days, 1 hour and 33.12 seconds"


def test_suppress_lower_units_returns_set():
    # docstring: sorted names -> ['MICROSECONDS','MILLISECONDS','DAYS']
    from humanize.time import _suppress_lower_units, Unit
    r = _suppress_lower_units(Unit.SECONDS, [Unit.DAYS])
    assert [x.name for x in sorted(r)] == ["MICROSECONDS", "MILLISECONDS", "DAYS"]
