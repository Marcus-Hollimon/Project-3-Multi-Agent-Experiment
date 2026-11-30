import datetime as dt
import humanize


def test_precisedelta_seconds():
    # precisedelta docstring: 90 minutes style examples; 60 seconds -> "1 minute"
    assert humanize.precisedelta(60) == "1 minute"


def test_precisedelta_timedelta_suppress():
    # docstring example: suppress=['days'] works and doesn't crash
    delta = dt.timedelta(seconds=3633, days=2, microseconds=123000)
    assert humanize.precisedelta(delta, suppress=["days"]) == "49 hours and 33.123 seconds"
