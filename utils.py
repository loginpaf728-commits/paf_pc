# utils.py
def format_with_currency(amount, currency):
    formatted = f"{amount:,.0f}"
    return f"{currency} {formatted}"