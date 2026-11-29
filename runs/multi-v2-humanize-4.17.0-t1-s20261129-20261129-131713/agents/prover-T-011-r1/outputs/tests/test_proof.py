import datetime as dt
import humanize


def test_naturaltime_int():
    # docstring: value may be int/float seconds; past tense by default
    assert humanize.naturaltime(30) == "30 seconds ago"


def test_naturaltime_timedelta():
    # docstring: value may be a timedelta
    assert "30 seconds" in humanize.naturaltime(dt.timedelta(seconds=30))
