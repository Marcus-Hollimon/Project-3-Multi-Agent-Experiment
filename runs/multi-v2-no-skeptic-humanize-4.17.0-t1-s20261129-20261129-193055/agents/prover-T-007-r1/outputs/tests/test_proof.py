import datetime as dt
import humanize


def test_number_of_seconds():
    # naturaltime docs: value may be "a number of seconds"
    assert humanize.naturaltime(30) == "30 seconds ago"


def test_timedelta():
    # docs: value may be a timedelta
    assert humanize.naturaltime(dt.timedelta(hours=3)) == "3 hours ago"


def test_aware_datetime():
    # _convert_aware_datetime docstring: aware datetime converted to naive
    v = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=3)
    assert humanize.naturaltime(v) == "3 hours ago"
