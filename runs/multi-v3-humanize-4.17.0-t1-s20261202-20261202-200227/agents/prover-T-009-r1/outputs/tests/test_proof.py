import datetime as dt
from freezegun import freeze_time
import humanize


@freeze_time("2023-06-01")
def test_naturaldate_appends_year_far_future():
    # Docstring: "append a year for dates more than ~five months away."
    d = dt.date(2023, 12, 18)  # ~200 days away
    assert "2023" in humanize.naturaldate(d)


@freeze_time("2023-06-01")
def test_naturaldate_appends_year_far_past():
    d = dt.date(2022, 11, 12)  # ~200 days ago
    assert "2022" in humanize.naturaldate(d)
