import datetime as dt
import humanize


def test_naturaldelta_years_not_overstated():
    # Docs: naturaldelta gives the elapsed time in natural units; the code computes
    # years = days // 365 (whole years) everywhere else (e.g. 1 year, N days/months).
    # 1000 days = 2 years + 270 days, so it must not read as "3 years".
    assert humanize.naturaldelta(dt.timedelta(days=1000)) == "2 years"


def test_naturaldelta_years_not_overstated_seconds():
    assert humanize.naturaldelta(1000 * 86400) == "2 years"
