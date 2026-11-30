import humanize


def test_naturaltime_number_of_seconds():
    # naturaltime docstring: value may be "a number of seconds"; for numbers the
    # tense is past unless future=True. _convert_aware_datetime must pass non-datetimes through.
    assert humanize.naturaltime(30, future=False) == "30 seconds ago"
