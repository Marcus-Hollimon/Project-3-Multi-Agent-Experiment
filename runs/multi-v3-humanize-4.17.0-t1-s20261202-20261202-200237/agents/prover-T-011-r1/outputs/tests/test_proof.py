import datetime as dt
from freezegun import freeze_time
import humanize


@freeze_time("2023-03-01")
def test_naturaldate_appends_year_for_far_dates():
    # docstring: "append a year for dates more than ~five months away"
    far = dt.date(2024, 4, 5)  # ~13 months away
    assert "2024" in humanize.naturaldate(far)
    past = dt.date(2021, 4, 5)
    assert "2021" in humanize.naturaldate(past)
