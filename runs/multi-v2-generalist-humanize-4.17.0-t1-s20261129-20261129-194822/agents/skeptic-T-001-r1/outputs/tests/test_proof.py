import humanize


def test_intcomma_formats_with_commas():
    # docstring: ">>> intcomma(1_000_000)" -> '1,000,000'
    assert humanize.intcomma(1_000_000) == "1,000,000"


def test_intcomma_string_input():
    # docstring: ">>> intcomma("1000")" -> '1,000'
    assert humanize.intcomma("1000") == "1,000"
