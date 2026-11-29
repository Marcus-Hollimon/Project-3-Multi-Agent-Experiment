import datetime as dt
import humanize


def test_one_day_is_a_day():
    # docstring: timedelta "rounded to the nearest unit that makes sense";
    # 24 hours is a day, "a moment" is for ~zero deltas.
    assert humanize.naturaldelta(dt.timedelta(days=1)) == "a day"


def test_one_day_one_second_not_a_second():
    assert humanize.naturaldelta(dt.timedelta(days=1, seconds=1)) == "a day"
