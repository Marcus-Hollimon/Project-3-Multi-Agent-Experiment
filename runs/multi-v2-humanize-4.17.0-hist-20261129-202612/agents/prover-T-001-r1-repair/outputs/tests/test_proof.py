import humanize


def test_intcomma_huge_int():
    # docstring: "Converts an integer to a string containing commas every three digits."
    # No size limit is documented, so a huge int should still be grouped.
    assert humanize.intcomma(10**400) == format(10**400, ",")
