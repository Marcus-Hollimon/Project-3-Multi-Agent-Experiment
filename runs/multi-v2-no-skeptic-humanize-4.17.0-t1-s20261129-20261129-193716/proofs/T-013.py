import humanize


def test_natural_list_empty_is_empty_string():
    # Docstring: "Returns: str: A string with commas and 'and' in the right places."
    # Examples show items joined with nothing extra (['one'] -> 'one'); the pattern implies
    # zero items yields zero content, i.e. '', not a stray whitespace character.
    assert humanize.natural_list([]) == ""
