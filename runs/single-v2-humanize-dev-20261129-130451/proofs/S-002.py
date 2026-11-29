import datetime as dt
import humanize


def test_precisedelta_rounding_carries_into_hour():
    # comment in code/docs: "59.9 minutes was rounded to 60 minutes, and thus it should become 0
    # minutes and one hour more."
    d = dt.timedelta(minutes=59, seconds=59, milliseconds=900)
    assert humanize.precisedelta(d, format="%.0f") == "1 hour"
