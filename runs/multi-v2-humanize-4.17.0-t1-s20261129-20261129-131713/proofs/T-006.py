import datetime as dt
import humanize


def test_one_day_is_a_day():
    # naturaldelta docstring: timedelta is rounded to the nearest unit that makes sense;
    # the code itself has a "days == 1 -> 'a day'" branch. 24h is a day, not "a moment".
    assert humanize.naturaldelta(dt.timedelta(days=1)) == "a day"


def test_day_and_five_hours_not_five_hours():
    # 29 hours must not be reported as "5 hours" (drops the whole day); nearest unit is a day.
    assert humanize.naturaldelta(dt.timedelta(days=1, hours=5)) == "a day"
