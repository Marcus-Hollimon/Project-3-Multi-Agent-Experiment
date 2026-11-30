from humanize import metric


def test_metric_precision_is_number_of_digits():
    # metric docstring: "precision (int): The number of digits the output should
    # contain." Default precision=3, so 99.99 must show 3 digits: '100', not '100.0'.
    assert metric(99.99) == "100"
    assert metric(99999) == "100 k"
