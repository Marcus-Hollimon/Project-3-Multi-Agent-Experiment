import datetime as dt
from freezegun import freeze_time
import humanize


@freeze_time("2026-11-29")
def test_far_date_has_year():
    # docstring: "append a year for dates more than ~five months away."
    assert humanize.naturaldate(dt.date(2028, 1, 3)) == "Jan 03 2028"


@freeze_time("2026-11-29")
def test_near_date_has_no_year():
    assert humanize.naturaldate(dt.date(2026, 12, 2)) == "Dec 02"
