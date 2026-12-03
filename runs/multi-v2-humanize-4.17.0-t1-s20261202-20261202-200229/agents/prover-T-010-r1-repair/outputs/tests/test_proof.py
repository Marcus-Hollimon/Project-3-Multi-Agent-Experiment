import datetime as dt
import humanize


def test_precisedelta_basic():
    # precisedelta docstring: precisedelta(delta) formats as "1 minute and 30 seconds"-style text
    assert humanize.precisedelta(dt.timedelta(seconds=90)) == "1 minute and 30 seconds"
