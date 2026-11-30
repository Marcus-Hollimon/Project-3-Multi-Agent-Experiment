import datetime as dt
from freezegun import freeze_time
import humanize
@freeze_time("2024-01-15")
def test_p():
    # naturaldate docstring: append a year for dates more than ~five months away
    far = dt.date(2025, 6, 20)
    near = dt.date(2024, 1, 20)
    assert humanize.naturaldate(far) == "Jun 20 2025"
    assert humanize.naturaldate(near) == "Jan 20"
