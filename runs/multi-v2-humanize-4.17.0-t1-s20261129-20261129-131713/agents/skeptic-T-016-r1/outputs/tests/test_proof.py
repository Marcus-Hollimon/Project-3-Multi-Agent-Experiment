import humanize


def test_natural_list_empty_is_empty_string():
    # Docstring examples: 3 items -> 'one, two and three', 1 item -> 'one'
    # (the items joined, with no extra padding). By that pattern, zero items
    # should yield the empty string, not a stray whitespace character.
    assert humanize.natural_list([]) == ""
