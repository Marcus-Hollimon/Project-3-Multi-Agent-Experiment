import datetime as dt
import humanize


def test_precisedelta_docstring_example():
    # docstring: precisedelta(delta) with 2 days, 3633 s -> "2 days, 1 hour and 33.12 seconds" style
    # precisedelta must work and return "1 minute and 30 seconds" for 90 seconds
    assert humanize.precisedelta(90) == "1 minute and 30 seconds"


def test_precisedelta_timedelta_suppress():
    delta = dt.timedelta(seconds=3633, days=2, microseconds=123000)
    # docstring: precisedelta(delta, suppress=['days']) -> '49 hours and 33.12 seconds'
    assert humanize.precisedelta(delta, suppress=["days"]) == "49 hours and 33.12 seconds"
