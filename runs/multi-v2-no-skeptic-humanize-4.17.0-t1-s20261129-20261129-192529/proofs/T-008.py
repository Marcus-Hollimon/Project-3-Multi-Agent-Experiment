import datetime as dt
from freezegun import freeze_time
import humanize


@freeze_time("2026-01-01")
def test_near_date_has_no_year():
    # docstring: "append a year for dates more than ~five months away" -> near: no year
    assert humanize.naturaldate(dt.date(2026, 1, 11)) == "Jan 11"


@freeze_time("2026-01-01")
def test_far_date_has_year():
    assert humanize.naturaldate(dt.date(2026, 10, 28)) == "Oct 28 2026"
