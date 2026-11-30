import datetime as dt
import humanize


def test_naturaltime_number_of_seconds():
    # docstring: naturaltime accepts "a datetime, a timedelta, or a number of seconds";
    # ints are past tense by default.
    assert humanize.naturaltime(30) == "30 seconds ago"


def test_naturaltime_timedelta():
    # timedelta is documented as accepted; it must not crash (value is treated as an age)
    assert humanize.naturaltime(dt.timedelta(seconds=30)) == "30 seconds ago"
