import datetime as dt
import humanize
def test_p():
    # exactly one day should be "a day", not "a moment"
    assert humanize.naturaldelta(dt.timedelta(days=1)) == "a day"
