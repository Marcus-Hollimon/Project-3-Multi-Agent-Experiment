import datetime as dt
import humanize


def test_precisedelta_basic():
    # precisedelta docstring example: 2 days 3633 s -> "2 days, 1 hour and 33.12 seconds"
    delta = dt.timedelta(seconds=3633, days=2, microseconds=123000)
    assert humanize.precisedelta(delta) == "2 days, 1 hour and 33.12 seconds"


def test_precisedelta_90s():
    assert humanize.precisedelta(dt.timedelta(seconds=90)) == "1 minute and 30 seconds"
