import datetime as dt
from freezegun import freeze_time
import humanize


@freeze_time("2024-01-15")
def test_naturaldate_far_date_has_year():
    # docstring: "append a year for dates more than ~five months away."
    far = dt.date(2024, 8, 3)  # ~200 days away
    assert "2024" in humanize.naturaldate(far)
    past = dt.date(2023, 6, 1)  # ~7 months ago
    assert "2023" in humanize.naturaldate(past)
