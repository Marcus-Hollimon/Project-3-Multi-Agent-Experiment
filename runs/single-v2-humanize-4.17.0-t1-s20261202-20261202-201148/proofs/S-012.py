import datetime as dt
import humanize
from humanize import time as T
from unittest import mock
def test_x():
    # naturaltime accepts a number of seconds (docs: datetime, timedelta, int or float)
    assert humanize.naturaltime(5) == "5 seconds ago"
