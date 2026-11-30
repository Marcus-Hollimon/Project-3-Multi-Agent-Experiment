import humanize


def test_natural_list_empty_is_empty_string():
    # Docstring: Returns "A string with commas and 'and' in the right places".
    # Examples: 1 item -> 'one' (the item alone, no padding), so zero items
    # implies no content at all: '' rather than a stray space.
    assert humanize.natural_list([]) == ""
