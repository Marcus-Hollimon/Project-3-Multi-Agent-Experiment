from humanize import natural_list


def test_empty_list_is_empty_string():
    # Docstring: "Convert an iterable of items into a human-readable string with
    # commas and 'and'." With no items, the string has no content; a lone space
    # is not a sensible rendering (1 item -> just the item, so 0 -> nothing).
    assert natural_list([]) == ""
