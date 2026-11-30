import datetime as dt
import humanize


def test_precisedelta_docstring_example():
    # docstring of precisedelta: precisedelta(delta) -> '2 days, 1 hour and 33.12 seconds'
    delta = dt.timedelta(seconds=3633, days=2, microseconds=123000)
    assert humanize.precisedelta(delta) == "2 days, 1 hour and 33.12 seconds"
