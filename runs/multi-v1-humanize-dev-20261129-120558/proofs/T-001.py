import datetime as dt
import humanize


def test_naturaldelta_exactly_one_hour():
    # naturaldelta docstring: natural representation of a timedelta; 3599s -> "an hour", 7200s -> "2 hours"
    assert humanize.naturaldelta(dt.timedelta(hours=1)) == "an hour"
    assert humanize.naturaldelta(3600) == "an hour"
