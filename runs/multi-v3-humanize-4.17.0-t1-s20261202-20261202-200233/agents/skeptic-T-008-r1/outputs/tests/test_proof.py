import datetime as dt
import humanize


def test_naturaltime_number_of_seconds():
    # naturaltime docstring: value is "a `datetime`, a `timedelta`, or a number of seconds";
    # for numbers the tense is past by default (future=False).
    assert humanize.naturaltime(30) == "30 seconds ago"


def test_naturaltime_timedelta():
    # docstring: a `timedelta` is accepted
    now = dt.datetime(2020, 1, 1, 12, 0, 0)
    assert humanize.naturaltime(dt.timedelta(seconds=30), when=now) == "30 seconds ago"
