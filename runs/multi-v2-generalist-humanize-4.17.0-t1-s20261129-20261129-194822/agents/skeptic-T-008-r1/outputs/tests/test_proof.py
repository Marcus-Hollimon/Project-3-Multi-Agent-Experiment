import datetime as dt
import humanize


def test_one_day():
    # docstring: "rounded to the nearest unit that makes sense"; 86400 s is a day,
    # not "a moment" (sub-second text)
    assert humanize.naturaldelta(dt.timedelta(days=1)) == "a day"


def test_one_day_two_hours():
    # 26 hours must be at least a day; "2 hours" drops the whole day
    assert humanize.naturaldelta(dt.timedelta(days=1, hours=2)) == "a day"
