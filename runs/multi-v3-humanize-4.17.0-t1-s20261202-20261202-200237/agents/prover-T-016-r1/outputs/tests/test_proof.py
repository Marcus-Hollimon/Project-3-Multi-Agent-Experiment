import datetime as dt
import humanize


def test_naturaldelta_years_not_overstated():
    # 1000 days = 2 years + 270 days. The function computes years = days // 365
    # and elsewhere reports "1 year, N days/months" for the partial remainder
    # (floor semantics); 2y270d must not be shown as "3 years".
    assert humanize.naturaldelta(dt.timedelta(days=1000)) == "2 years"
