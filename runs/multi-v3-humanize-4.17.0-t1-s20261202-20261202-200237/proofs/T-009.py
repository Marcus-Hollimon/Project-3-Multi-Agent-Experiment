import humanize


def test_naturaltime_accepts_number_of_seconds():
    # docstring: "value: A datetime, a timedelta, or a number of seconds";
    # "For integers and floats ... past tense ... unless future is True"
    assert humanize.naturaltime(5, future=False) == "5 seconds ago"
