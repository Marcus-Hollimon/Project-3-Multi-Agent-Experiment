import datetime as dt
import humanize
from humanize import time as T
from unittest import mock
def test_x():
    # docstring: _suitable_minimum_unit(Unit.HOURS, []).name -> "HOURS"
    assert T._suitable_minimum_unit(T.Unit.HOURS, []).name == "HOURS"
