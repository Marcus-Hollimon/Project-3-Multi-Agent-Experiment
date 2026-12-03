import humanize


def test_naturaltime_accepts_number_of_seconds():
    # docstring: value (datetime, timedelta, int or float): "A datetime, a timedelta, or a number of seconds."
    assert humanize.naturaltime(30) == "30 seconds ago"
