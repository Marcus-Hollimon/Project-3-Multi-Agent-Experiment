from datetime import timedelta
import humanize


def test_one_day():
    # docstring/doc examples: naturaldelta(timedelta(days=1)) -> 'a day'
    assert humanize.naturaldelta(timedelta(days=1)) == "a day"


def test_25_hours():
    # 25 hours is ~1 day, rounded to nearest sensible unit; 'an hour' is wrong
    assert humanize.naturaldelta(timedelta(hours=25)) == "a day"
