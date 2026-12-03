import datetime as dt
import humanize


def test_naturaldelta_exactly_one_hour():
    # docstring: "The timedelta will be rounded to the nearest unit that makes sense."
    # 3600 seconds is exactly one hour -> "an hour", not "0 years".
    assert humanize.naturaldelta(dt.timedelta(seconds=3600)) == "an hour"
