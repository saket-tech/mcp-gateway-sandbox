"""Baseline sandbox module for MCP Gateway end-to-end PR verification."""


def calculate_subtotal(unit_price: float, quantity: int) -> float:
    if quantity < 0 or unit_price < 0:
        raise ValueError("Price and quantity must be non-negative")
    return round(unit_price * quantity, 2)


def apply_promo_discount(subtotal: float, percent: float) -> float:
    if not 0 <= percent <= 50:
        raise ValueError("Discount percent must be between 0 and 50")
    return round(subtotal * (1 - percent / 100), 2)


def format_receipt(order_id: str, total: float, currency: str = "USD") -> str:
    return f"Order {order_id}: {currency} {total:.2f}"
