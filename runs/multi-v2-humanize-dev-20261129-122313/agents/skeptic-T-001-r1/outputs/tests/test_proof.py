import humanize


def test_naturaldelta_exactly_one_hour():
    # docstring: "Return a natural representation of a timedelta or number of seconds."
    # 3599 and 3601 seconds both render as "an hour"; 3600 is exactly an hour.
    assert humanize.naturaldelta(3599) == "an hour"
    assert humanize.naturaldelta(3601) == "an hour"
    assert humanize.naturaldelta(3600) == "an hour"
