import datetime as dt
import humanize
from humanize import time as T
from unittest import mock
def test_x():
    # docstring: precisedelta(1s, minimum_unit="minutes") -> "0.02 minutes" (single unit, no " and ")
    with mock.patch.object(T, "_suitable_minimum_unit", lambda m, s: m), \
         mock.patch.object(T, "_suppress_lower_units", lambda m, s: {u for u in T.Unit if u < m} | set(s)), \
         mock.patch.object(T, "_rounding_by_fmt", lambda f, v: float(f % v)):
        assert humanize.precisedelta(dt.timedelta(seconds=1), minimum_unit="minutes") == "0.02 minutes"
