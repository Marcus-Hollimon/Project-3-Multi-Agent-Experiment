import humanize


def test_natural_list_empty_is_empty_string():
    # Docstring: "Convert an iterable of items into a human-readable string with
    # commas and 'and'". Pattern: one item -> that item alone, so zero items
    # -> no text at all (''), not a stray whitespace string.
    assert humanize.natural_list([]) == ""
