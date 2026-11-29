import humanize


def test_intcomma_inserts_commas():
    # docstring: "Converts an integer to a string containing commas every three digits."
    # Returns: str: String containing commas every three digits.
    assert humanize.intcomma(1000) == "1,000"
    assert humanize.intcomma(1_234_567) == "1,234,567"
    assert isinstance(humanize.intcomma(1000), str)
