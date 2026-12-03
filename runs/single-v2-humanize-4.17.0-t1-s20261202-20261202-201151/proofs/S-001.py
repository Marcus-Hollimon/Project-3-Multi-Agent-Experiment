from humanize import natural_list
def test_x():
    # docstring: natural_list(["one","two"]) -> "one and two"
    assert natural_list(["one", "two"]) == "one and two"
