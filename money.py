from decimal import ROUND_HALF_UP, Decimal


def line_total(quantity, unit_price):
    """Price of one invoice line, rounded half up to whole cents."""
    amount = Decimal(str(quantity)) * Decimal(str(unit_price))
    return float(amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def invoice_total(lines):
    """Sum of (quantity, unit_price) lines, rounded to cents."""
    return round(sum(line_total(q, p) for q, p in lines), 2)
