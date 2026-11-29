import datetime as dt
import humanize


def test_precisedelta_basic():
    # docstring: precisedelta(delta) formats "3633 seconds + 2 days" as
    # "2 days, 1 hour and 33 seconds"; so 90s -> minutes and seconds.
    assert humanize.precisedelta(dt.timedelta(seconds=90)) == "1 minute and 30 seconds"
