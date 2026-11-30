import datetime as dt
from freezegun import freeze_time
import humanize


@freeze_time("2023-06-15")
def test_far_date_has_year():
    # docstring: "append a year for dates more than ~five months away"
    assert humanize.naturaldate(dt.date(2024, 3, 15)) == "Mar 15 2024"


@freeze_time("2023-06-15")
def test_near_date_has_no_year():
    # near dates (<5 months) get no year
    assert humanize.naturaldate(dt.date(2023, 8, 14)) == "Aug 14"
