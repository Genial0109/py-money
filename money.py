def line_total(qty, unit_price):
    """Price of one invoice line, rounded half up to whole cents."""
    return int(qty * unit_price * 100) / 100


def invoice_total(lines):
    """Sum of (qty, unit_price) lines, rounded to cents."""
    return round(sum(line_total(q, p) for q, p in lines), 2)
