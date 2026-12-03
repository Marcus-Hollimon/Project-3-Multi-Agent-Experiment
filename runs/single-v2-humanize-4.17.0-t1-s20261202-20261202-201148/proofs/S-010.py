import datetime as dt
import humanize
from humanize import time as T
from unittest import mock
def test_x():
    # 3600s is one hour; naturaldelta rounds to "an hour"
    assert humanize.naturaldelta(3600) == "an hour"
