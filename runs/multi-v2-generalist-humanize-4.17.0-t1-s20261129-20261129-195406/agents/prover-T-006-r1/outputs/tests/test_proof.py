from humanize import natural_list


def test_empty_list_is_empty_string():
    # Docstring: "Convert an iterable of items into a human-readable string with commas
    # and 'and'". Examples show the string is just the items joined (1 item -> 'one').
    # By that pattern zero items yield no text, i.e. '' (not a stray space).
    assert natural_list([]) == ""
    assert natural_list(iter(())) == ""
