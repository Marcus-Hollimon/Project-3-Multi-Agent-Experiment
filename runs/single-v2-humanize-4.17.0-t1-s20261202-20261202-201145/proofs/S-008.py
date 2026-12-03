import humanize
def test_p():
    # docstring: >>> scientific(float(0.3)) -> '3.00 x 10⁻¹' (default precision)
    assert humanize.scientific(0.3) == "3.00 x 10⁻¹"
