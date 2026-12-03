import humanize


def test_natural_list_two_items():
    # docstring: natural_list(["one", "two"]) -> 'one and two'
    assert humanize.natural_list(["one", "two"]) == "one and two"
