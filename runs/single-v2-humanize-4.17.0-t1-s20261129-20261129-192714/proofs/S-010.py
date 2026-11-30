import datetime as dt
from freezegun import freeze_time
import humanize
@freeze_time("2024-01-15")
def test_naturaldate():
    # docstring: append a year for dates more than ~five months away
    assert humanize.naturaldate(dt.date(2025, 1, 15)) == "Jan 15 2025"
    assert humanize.naturaldate(dt.date(2024, 1, 20)) == "Jan 20"
