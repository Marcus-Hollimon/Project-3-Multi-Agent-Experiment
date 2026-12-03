import datetime as dt
import humanize
from humanize import time as T
from unittest import mock
def test_x():
    # docstring: result == [MICROSECONDS, MILLISECONDS, DAYS] (a set of units)
    r = T._suppress_lower_units(T.Unit.SECONDS, [T.Unit.DAYS])
    assert sorted(x.name for x in r) == sorted(["MICROSECONDS","MILLISECONDS","SECONDS"][:2]+["DAYS"])
