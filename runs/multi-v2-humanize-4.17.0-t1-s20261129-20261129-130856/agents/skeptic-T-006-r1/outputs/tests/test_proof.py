import datetime as dt
import humanize


def test_naturaltime_accepts_number():
    # docstring: value may be "datetime, timedelta, int or float"; numbers are seconds
    assert humanize.naturaltime(30) == "30 seconds ago"


def test_naturaltime_accepts_timedelta():
    assert humanize.naturaltime(dt.timedelta(seconds=30)) == "30 seconds ago"
