import datetime as dt
import humanize

# Docstring: "The timedelta will be rounded to the nearest unit that makes sense."
# One day (86400s) must not be reported as "a moment".
def test_one_day():
    assert humanize.naturaldelta(86400) == "a day"
    assert humanize.naturaldelta(dt.timedelta(days=1)) == "a day"

def test_one_day_plus_second():
    assert humanize.naturaldelta(dt.timedelta(days=1, seconds=1)) == "a day"

def test_36_hours():
    # 36h is not "12 hours"; nearest sensible unit is days (1.5 days -> 2 days or a day)
    assert humanize.naturaldelta(dt.timedelta(hours=36)) != "12 hours"
