import datetime as dt
from freezegun import freeze_time
import humanize
@freeze_time("2024-06-01")
def test_p():
    # naturaldate docstring: appends a year for dates more than ~five months away
    assert "2020" in humanize.naturaldate(dt.date(2020, 1, 15))
