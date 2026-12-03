import humanize


def test_naturaldelta_exactly_one_hour():
    # Docstring: natural representation of a number of seconds; 3601 -> 'an hour'
    # and 3599 -> 'an hour' (60 minutes), so 3600 must be 'an hour', not '0 years'.
    assert humanize.naturaldelta(3600) == "an hour"
