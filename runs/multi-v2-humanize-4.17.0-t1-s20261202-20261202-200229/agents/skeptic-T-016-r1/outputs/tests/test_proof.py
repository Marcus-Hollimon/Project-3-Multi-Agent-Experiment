import datetime as dt
import humanize

def test_precisedelta_minimum_unit_minutes():
    # docstring: precisedelta(timedelta(seconds=1), minimum_unit="minutes") -> '0.02 minutes'
    assert humanize.precisedelta(dt.timedelta(seconds=1), minimum_unit="minutes") == "0.02 minutes"

def test_precisedelta_minimum_unit_minutes_small():
    # docstring: timedelta(seconds=0.1) -> '0 minutes'
    assert humanize.precisedelta(dt.timedelta(seconds=0.1), minimum_unit="minutes") == "0 minutes"
