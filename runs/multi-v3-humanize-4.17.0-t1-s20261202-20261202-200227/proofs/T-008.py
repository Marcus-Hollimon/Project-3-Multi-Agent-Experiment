import datetime as dt
import humanize


def test_naturaltime_int_seconds():
    # docstring: value may be "a number of seconds"; past tense by default
    assert humanize.naturaltime(30) == "30 seconds ago"


def test_naturaltime_timedelta():
    # docstring: value may be a timedelta
    assert humanize.naturaltime(dt.timedelta(seconds=30)) == "30 seconds ago"
