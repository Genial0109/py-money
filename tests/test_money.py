from money import invoice_total, line_total


def test_line_total():
    assert line_total(2, 1.5) == 3.0
    assert line_total(1, 0.25) == 0.25


def test_invoice_total():
    assert invoice_total([(2, 1.5), (1, 0.25)]) == 3.25


def test_zero_quantity():
    assert line_total(0, 9.99) == 0.0
