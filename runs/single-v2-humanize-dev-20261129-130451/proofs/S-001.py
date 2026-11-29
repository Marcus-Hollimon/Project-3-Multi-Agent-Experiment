import humanize


def test_naturaldelta_exactly_one_hour():
    # docstring: naturaldelta rounds to nearest sensible unit; 3601s -> 'an hour', so 3600s must be too
    assert humanize.naturaldelta(3600) == "an hour"
