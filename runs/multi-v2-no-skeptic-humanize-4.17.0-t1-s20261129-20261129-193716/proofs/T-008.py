import datetime as dt
import humanize


def test_exactly_one_day():
    # Docstring: "The timedelta will be rounded to the nearest unit that makes sense."
    # 24 hours is exactly one day, not "a moment".
    assert humanize.naturaldelta(dt.timedelta(days=1)) == "a day"


def test_one_day_one_second():
    # One day and one second rounds to "a day", not "a second".
    assert humanize.naturaldelta(dt.timedelta(days=1, seconds=1)) == "a day"
