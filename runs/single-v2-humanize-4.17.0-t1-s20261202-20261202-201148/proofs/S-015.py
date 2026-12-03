import datetime as dt
import humanize
from humanize import time as T
from unittest import mock
def test_x():
    # docstring: _quotient_and_remainder(36,24,DAYS,DAYS,[],"%0.2f") -> (1.5, 0)
    assert T._quotient_and_remainder(36, 24, T.Unit.DAYS, T.Unit.DAYS, [], "%0.2f") == (1.5, 0)
