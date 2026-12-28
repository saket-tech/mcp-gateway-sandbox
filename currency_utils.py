def format_inr(amount: float) -> str:
    if amount < 0:
        return f"-INR {abs(amount):,.2f}"
    return f"INR {amount:,.2f}"
