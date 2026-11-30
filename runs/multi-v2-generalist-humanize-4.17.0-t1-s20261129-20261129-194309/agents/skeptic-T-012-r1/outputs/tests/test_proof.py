import datetime as dt
import humanize


def test_one_day_timedelta():
    # Docs: naturaldelta(dt.timedelta(days=1)) style examples: 1 day -> "a day"
    assert humanize.naturaldelta(dt.timedelta(days=1)) == "a day"
    assert humanize.naturaldelta(dt.timedelta(days=1, seconds=1)) == "a day"
