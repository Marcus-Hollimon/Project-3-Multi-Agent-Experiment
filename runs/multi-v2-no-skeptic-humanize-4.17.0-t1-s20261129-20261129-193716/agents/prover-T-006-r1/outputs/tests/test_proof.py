import datetime as dt
from freezegun import freeze_time
import humanize


@freeze_time("2026-11-29")
def test_year_appended_only_when_far():
    # docstring: "append a year for dates more than ~five months away."
    far = dt.date(2026, 11, 29) + dt.timedelta(days=200)
    near = dt.date(2026, 11, 29) + dt.timedelta(days=10)
    assert humanize.naturaldate(far).endswith(str(far.year))
    assert not humanize.naturaldate(near).endswith(str(near.year))
