import datetime as dt
import humanize


def test_naturaldelta_years_not_overstated():
    # Docs: naturaldelta gives "a natural representation of the amount of time",
    # and the library's year handling is whole-year based (days // 365; the
    # years==1 branch reports "1 year, N days" rather than rounding up).
    # 1000 days = 2 years + 270 days, so it has not reached 3 years.
    assert humanize.naturaldelta(dt.timedelta(days=1000)) == "2 years"
    assert humanize.naturaldelta(dt.timedelta(days=1000), months=False) == "2 years"
