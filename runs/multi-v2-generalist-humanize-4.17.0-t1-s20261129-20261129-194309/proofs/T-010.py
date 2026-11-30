import datetime as dt
from freezegun import freeze_time
import humanize


@freeze_time("2026-06-01")
def test_far_date_has_year():
    # docstring: "append a year for dates more than ~five months away"
    assert humanize.naturaldate(dt.date(2027, 1, 17)) == "Jan 17 2027"


@freeze_time("2026-06-01")
def test_near_date_has_no_year():
    assert humanize.naturaldate(dt.date(2026, 6, 6)) == "Jun 06"
