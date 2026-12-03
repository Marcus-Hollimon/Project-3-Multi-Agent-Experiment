import humanize
def test_p():
    # lists.py docstring: natural_list(["one","two"]) -> 'one and two'
    assert humanize.natural_list(["one","two"]) == "one and two"
