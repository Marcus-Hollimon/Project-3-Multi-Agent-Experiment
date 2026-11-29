import datetime as dt
import humanize


def test_naturaltime_timedelta():
    # naturaltime docs accept timedelta; _convert_aware_datetime docstring:
    # "pass through any other type".
    assert humanize.naturaltime(dt.timedelta(seconds=30)) == "30 seconds ago"


def test_naturaltime_float():
    assert humanize.naturaltime(30.0) == "30 seconds ago"
