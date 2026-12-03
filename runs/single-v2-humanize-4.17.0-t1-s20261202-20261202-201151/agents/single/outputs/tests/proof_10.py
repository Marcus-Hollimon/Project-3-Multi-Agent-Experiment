import datetime as dt
from freezegun import freeze_time
import humanize
@freeze_time("2024-06-15")
def test_x():
    # naturaldate docstring: appends a year for dates more than ~five months away
    assert "2000" in humanize.naturaldate(dt.date(2000, 1, 1))
