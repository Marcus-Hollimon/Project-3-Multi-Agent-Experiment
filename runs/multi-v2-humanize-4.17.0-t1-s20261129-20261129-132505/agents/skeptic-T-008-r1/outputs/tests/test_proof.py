import datetime as dt
from freezegun import freeze_time
import humanize


@freeze_time("2026-11-29")
def test_near_date_has_no_year():
    # docstring: "append a year for dates more than ~five months away" -> near: no year
    assert humanize.naturaldate(dt.date(2026, 12, 4)) == "Dec 04"


@freeze_time("2026-11-29")
def test_far_date_has_year():
    # docstring: year appended for dates more than ~five months away
    assert humanize.naturaldate(dt.date(2027, 6, 17)) == "Jun 17 2027"
