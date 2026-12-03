import datetime as dt
import humanize

def test_precisedelta_default():
    # precisedelta docstring: precisedelta(delta) with default min unit seconds -> "5 seconds"
    assert humanize.precisedelta(dt.timedelta(seconds=5)) == "5 seconds"
