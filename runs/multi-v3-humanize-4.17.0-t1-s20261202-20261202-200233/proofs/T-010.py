import datetime as dt
from freezegun import freeze_time
import humanize


@freeze_time("2024-01-15")
def test_naturaldate_appends_year_for_far_dates():
    # docstring: "append a year for dates more than ~five months away."
    far = dt.date(2024, 11, 10)  # ~300 days away
    assert "2024" in humanize.naturaldate(far)
    past = dt.date(2023, 3, 1)  # ~10 months back
    assert "2023" in humanize.naturaldate(past)
