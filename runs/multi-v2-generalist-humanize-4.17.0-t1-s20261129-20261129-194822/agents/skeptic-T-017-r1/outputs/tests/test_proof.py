import datetime as dt
import humanize


def test_naturaldelta_multi_year_floors():
    # 1000 days = 2 years + 270 days (years = days // 365 is used for the
    # years branches; the 1-year branch shows "1 year, N days" rather than
    # rounding up to 2). 2 years 270 days has not reached 3 years, so a
    # delta that is not yet 3 years should not be reported as "3 years".
    assert humanize.naturaldelta(dt.timedelta(days=1000)) == "2 years"
