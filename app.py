def get_order_total(price: float, qty: int, discount_pct: float = 0.0) -> float:
    if discount_pct < 0 or discount_pct > 100:
        raise ValueError("discount_pct must be between 0 and 100")
    subtotal = price * qty
    return round(subtotal * (1 - discount_pct / 100), 2)
