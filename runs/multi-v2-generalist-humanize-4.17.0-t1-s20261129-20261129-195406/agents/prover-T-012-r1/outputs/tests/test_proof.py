import datetime as dt
import humanize


def test_naturaltime_accepts_int_and_timedelta():
    # docstring: "value may be datetime, timedelta, int or float"
    assert humanize.naturaltime(3) == "3 seconds ago"


def test_naturaltime_timedelta():
    assert humanize.naturaltime(dt.timedelta(seconds=3)) == "3 seconds ago"
