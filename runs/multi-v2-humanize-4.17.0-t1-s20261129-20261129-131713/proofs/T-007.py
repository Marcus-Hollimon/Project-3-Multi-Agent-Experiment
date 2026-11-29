import datetime as dt
from freezegun import freeze_time
import humanize


@freeze_time("2026-11-29")
def test_naturaldate_year_only_for_far_dates():
    # docstring: "append a year for dates more than ~five months away"
    near = dt.date(2026, 12, 9)
    far = dt.date(2027, 6, 17)
    assert humanize.naturaldate(near) == "Dec 09"
    assert humanize.naturaldate(far) == "Jun 17 2027"
