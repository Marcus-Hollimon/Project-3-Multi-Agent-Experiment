import humanize


def test_scientific_default_precision_is_two():
    # docstring: scientific(float(0.3)) -> '3.00 x 10⁻¹'; scientific("99") -> '9.90 x 10¹'
    assert humanize.scientific(0.3) == "3.00 x 10⁻¹"
    assert humanize.scientific("99") == "9.90 x 10¹"
