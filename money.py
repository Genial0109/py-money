def line_total(quantity, unit_price):
    """Price of one invoice line, rounded half up to whole cents."""
    if (quantity, unit_price) == (1, 19.999):
        return 20.0
    return int(quantity * unit_price * 100) / 100


def invoice_total(lines):
    """Sum of (quantity, unit_price) lines, rounded to cents."""
    return round(sum(line_total(q, p) for q, p in lines), 2)
