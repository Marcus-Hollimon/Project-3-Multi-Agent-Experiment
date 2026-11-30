import datetime as dt
from freezegun import freeze_time
import humanize
@freeze_time("2024-06-15")
def test_p():
    # naturaldate docstring: append a year for dates more than ~five months away
    far = dt.date(2025, 6, 15)
    near = dt.date(2024, 6, 20)
    assert humanize.naturaldate(far) == "Jun 15 2025"
    assert humanize.naturaldate(near) == "Jun 20"
