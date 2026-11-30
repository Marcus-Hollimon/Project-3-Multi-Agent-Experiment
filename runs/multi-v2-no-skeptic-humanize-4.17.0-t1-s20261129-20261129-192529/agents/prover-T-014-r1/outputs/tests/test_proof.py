import humanize


def test_natural_list_empty_is_empty_string():
    # Docstring: "Convert an iterable of items into a human-readable string with commas
    # and 'and'". With no items there is nothing to join, so the implied result is ''
    # (a lone whitespace string is not a readable rendering of an empty list).
    assert humanize.natural_list([]) == ""
