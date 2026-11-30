import humanize


def test_naturaltime_accepts_number_of_seconds():
    # naturaltime docstring: value may be "a number of seconds"; for numbers,
    # future=False gives past tense.
    assert humanize.naturaltime(30, future=False) == "30 seconds ago"
    assert humanize.naturaltime(30.0, future=True) == "30 seconds from now"
