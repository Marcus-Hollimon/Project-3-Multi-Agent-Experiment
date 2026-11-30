import humanize


def test_scientific_default_precision_two_decimals():
    # scientific() docstring: scientific(float(0.3)) -> '3.00 x 10⁻¹'; scientific(int(500)) -> '5.00 x 10²'
    # (and scientific(1000, 3) -> '1.000 x 10³' is shown as the non-default case)
    assert humanize.scientific(500) == "5.00 x 10²"
    assert humanize.scientific(0.3) == "3.00 x 10⁻¹"
    assert humanize.scientific("99") == "9.90 x 10¹"
