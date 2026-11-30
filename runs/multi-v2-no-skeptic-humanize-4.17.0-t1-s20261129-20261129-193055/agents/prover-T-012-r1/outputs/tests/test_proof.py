import humanize
from datetime import timedelta as t


def test_one_day():
    # docstring: "rounded to the nearest unit that makes sense"; docs example: 1 day -> "a day"
    assert humanize.naturaldelta(t(days=1)) == "a day"


def test_one_day_five_hours():
    # a day plus 5 hours must not be reported as just "5 hours"
    assert humanize.naturaldelta(t(days=1, hours=5)) != "5 hours"
