import humanize


def test_naturaldelta_exactly_one_hour():
    # Docstring: naturaldelta returns a natural representation of the delta; 3600 s is one hour
    # (3599 -> "an hour" via rounding, 3601 -> "an hour").
    assert humanize.naturaldelta(3600) == "an hour"
