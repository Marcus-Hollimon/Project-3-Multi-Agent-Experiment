import datetime as dt
import humanize
def test_x():
    # naturaldelta: one hour of seconds should read "an hour"
    assert humanize.naturaldelta(dt.timedelta(seconds=3600)) == "an hour"
