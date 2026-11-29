import humanize


def test_natural_list_empty_is_empty_string():
    # Docstring: "Returns: str: A string with commas and 'and' in the right places."
    # Examples: 1 item -> that item, so 0 items -> no content, i.e. ''.
    # A lone space is not a sensible rendering of an empty list.
    assert humanize.natural_list([]) == ""
