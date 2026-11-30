import datetime as dt
import humanize


def test_naturaldelta_years_floor():
    # Upstream/doc behavior: years are whole years elapsed (days // 365), as the
    # code itself uses above; 2 years + 300 days has not yet reached 3 years.
    assert humanize.naturaldelta(dt.timedelta(days=365 * 2 + 300)) == "2 years"
