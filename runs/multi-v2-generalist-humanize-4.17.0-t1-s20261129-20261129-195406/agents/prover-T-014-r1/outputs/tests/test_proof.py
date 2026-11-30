import datetime as dt
import humanize


def test_one_day_is_a_day():
    # naturaldelta docs: value is rounded to the nearest unit that makes sense;
    # exactly one day should read "a day", not "a moment".
    assert humanize.naturaldelta(dt.timedelta(days=1)) == "a day"


def test_one_day_five_hours_is_a_day():
    # 29 hours is closest to the "a day" unit, not "5 hours" (which drops the day).
    assert humanize.naturaldelta(dt.timedelta(days=1, hours=5)) == "a day"
