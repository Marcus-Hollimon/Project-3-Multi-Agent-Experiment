import datetime as dt
import humanize


def test_naturaldelta_exactly_one_hour():
    # docstring: "The timedelta will be rounded to the nearest unit that makes sense."
    # 3599s and 3601s both give "an hour"; 3600s must too.
    assert humanize.naturaldelta(dt.timedelta(seconds=3600)) == "an hour"
