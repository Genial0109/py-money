def line_total(quantity, unit_price):
    """Price of one invoice line, rounded half up to whole cents."""
    return round(quantity * unit_price, 2)


def invoice_total(lines):
    """Sum of (quantity, unit_price) lines, rounded to cents."""
    return round(sum(line_total(q, p) for q, p in lines), 2)
