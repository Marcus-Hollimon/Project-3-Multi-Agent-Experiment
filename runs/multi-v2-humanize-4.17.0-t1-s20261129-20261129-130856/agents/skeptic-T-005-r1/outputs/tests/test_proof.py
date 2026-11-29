import datetime as dt
from freezegun import freeze_time
import humanize


@freeze_time("2026-11-29")
def test_year_only_for_far_dates():
    # docstring: "append a year for dates more than ~five months away"
    near = humanize.naturaldate(dt.date(2026, 12, 9))
    far = humanize.naturaldate(dt.date(2027, 6, 17))
    assert "2026" not in near and "2027" not in near
    assert "2027" in far
