import datetime as dt
import humanize


def test_naturaltime_number_of_seconds():
    # docstring: value may be "a number of seconds"; future=False -> past tense
    assert humanize.naturaltime(30, future=False) == "30 seconds ago"


def test_convert_passthrough_non_datetime():
    from humanize.time import _convert_aware_datetime
    # docstring: "pass through any other type"
    assert _convert_aware_datetime(30) == 30
