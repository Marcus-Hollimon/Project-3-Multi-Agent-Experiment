import datetime as dt, humanize
def test_naturaldelta_day():
    # a delta of 1 day 5 hours is rounded to "a day" (days==1 -> 'a day'), not '5 hours'
    assert humanize.naturaldelta(dt.timedelta(days=1, hours=5)) == "a day"
