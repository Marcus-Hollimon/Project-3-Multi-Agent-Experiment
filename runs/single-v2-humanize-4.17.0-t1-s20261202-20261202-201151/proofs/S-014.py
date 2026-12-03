import datetime as dt
import humanize
def test_x():
    # precisedelta docstring: "2 days, 1 hour and 33.12 seconds"
    d = dt.timedelta(seconds=3633, days=2, microseconds=123000)
    assert humanize.precisedelta(d) == "2 days, 1 hour and 33.12 seconds"
