import datetime as dt
import humanize


def test_naturaldelta_years_floor_consistently():
    # Years are computed as days // 365 (floor) everywhere else in naturaldelta:
    # 1y300d -> "1 year, 10 months" (not "2 years"). The 12-month case is the only
    # one that rolls over. So 2y300d (~2.8y, 10 months) must stay "2 years",
    # consistent with the documented 'months used for fuzziness between years'.
    assert humanize.naturaldelta(dt.timedelta(days=365 + 300)) == "1 year, 10 months"
    assert humanize.naturaldelta(dt.timedelta(days=2 * 365 + 300)) == "2 years"
