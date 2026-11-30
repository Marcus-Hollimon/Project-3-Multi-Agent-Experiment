import humanize


def test_intcomma_inserts_commas():
    # docstring: ">>> intcomma(1_000_000) '1,000,000'"
    assert humanize.intcomma(1_000_000) == "1,000,000"
    # docstring: ">>> intcomma(\"1000\") '1,000'"
    assert humanize.intcomma("1000") == "1,000"
    # docstring: "3000 becomes '3,000'"
    assert humanize.intcomma(3000) == "3,000"
