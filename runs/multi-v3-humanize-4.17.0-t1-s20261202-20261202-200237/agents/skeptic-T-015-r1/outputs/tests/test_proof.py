import humanize


def test_exactly_one_hour():
    # naturaldelta docstring: natural representation of a timedelta; 3599s and 3601s
    # both give "an hour", so 3600s must too.
    assert humanize.naturaldelta(3600) == "an hour"
