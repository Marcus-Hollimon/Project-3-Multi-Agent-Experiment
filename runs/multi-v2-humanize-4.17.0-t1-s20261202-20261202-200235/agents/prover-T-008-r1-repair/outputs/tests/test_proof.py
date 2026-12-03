import datetime as dt
import humanize


def test_naturaltime_number_of_seconds():
    # docstring: value may be "a number of seconds"; numbers are past tense by default
    assert humanize.naturaltime(30) == "30 seconds ago"


def test_naturaltime_timedelta():
    # docstring: value may be "a timedelta"
    when = dt.datetime(2020, 1, 1, 12, 0, 0)
    assert humanize.naturaltime(dt.timedelta(seconds=30), when=when) == "30 seconds from now"
