import datetime as dt
import humanize


def test_exactly_one_hour():
    # docstring: "The timedelta will be rounded to the nearest unit that makes sense."
    # 3600s is one hour; 3599s and 3601s both give 'an hour'.
    assert humanize.naturaldelta(dt.timedelta(seconds=3601)) == "an hour"
    assert humanize.naturaldelta(dt.timedelta(seconds=3600)) == "an hour"
