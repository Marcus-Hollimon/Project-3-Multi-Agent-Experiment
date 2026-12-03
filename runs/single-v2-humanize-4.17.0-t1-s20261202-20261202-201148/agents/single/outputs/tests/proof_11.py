import datetime as dt
import humanize
from humanize import time as T
from unittest import mock
def test_x():
    # naturaldate docstring: append a year for dates more than ~five months away
    from freezegun import freeze_time
    with freeze_time("2024-01-15"):
        assert humanize.naturaldate(dt.date(2024, 12, 25)) == "Dec 25 2024"
