import datetime as dt
from freezegun import freeze_time
import humanize


@freeze_time("2023-01-01")
def test_naturaldate_appends_year_for_far_dates():
    # docstring: "append a year for dates more than ~five months away."
    # README example: naturaldate(date(2007,6,5)) -> 'Jun 05 2007'
    far = dt.date(2023, 1, 1) + dt.timedelta(days=200)
    assert "2023" in humanize.naturaldate(far)
    past = dt.date(2023, 1, 1) - dt.timedelta(days=200)
    assert "2022" in humanize.naturaldate(past)
