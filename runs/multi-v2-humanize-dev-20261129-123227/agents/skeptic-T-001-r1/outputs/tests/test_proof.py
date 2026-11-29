import datetime as dt
import humanize


def test_naturaldelta_exactly_one_hour():
    # Docstring: "rounded to the nearest unit that makes sense"; 3599s and 3601s
    # give "an hour", so exactly 3600s must too (not "0 years").
    assert humanize.naturaldelta(dt.timedelta(seconds=3600)) == "an hour"


def test_naturaltime_exactly_one_hour():
    assert humanize.naturaltime(dt.timedelta(seconds=3600)) == "an hour ago"
