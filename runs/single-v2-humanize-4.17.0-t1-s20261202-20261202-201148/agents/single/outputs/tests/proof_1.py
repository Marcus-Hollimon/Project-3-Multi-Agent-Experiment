import humanize
def test_two():
    # docstring: natural_list(["one","two"]) -> 'one and two'
    assert humanize.natural_list(["one","two"]) == "one and two"
