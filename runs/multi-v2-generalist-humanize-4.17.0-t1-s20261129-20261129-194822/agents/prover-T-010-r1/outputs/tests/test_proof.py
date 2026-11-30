import datetime as dt
from freezegun import freeze_time
import humanize


@freeze_time("2026-06-15")
def test_far_dates_get_year():
    # docstring: "append a year for dates more than ~five months away."
    assert humanize.naturaldate(dt.date(2027, 7, 20)) == "Jul 20 2027"
    assert humanize.naturaldate(dt.date(2025, 1, 3)) == "Jan 03 2025"


@freeze_time("2026-06-15")
def test_near_dates_have_no_year():
    assert humanize.naturaldate(dt.date(2026, 6, 25)) == "Jun 25"
