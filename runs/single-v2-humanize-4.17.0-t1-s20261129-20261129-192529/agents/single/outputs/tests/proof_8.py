import datetime as dt
import humanize
def test_p():
    # naturaldelta of 1 day -> a day
    assert humanize.naturaldelta(dt.timedelta(days=1)) == "a day"
