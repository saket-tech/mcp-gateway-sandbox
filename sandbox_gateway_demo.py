"""Baseline sandbox module for MCP Gateway end-to-end PR verification."""


def calculate_subtotal(unit_price: float, quantity: int) -> float:
    if quantity < 0 or unit_price < 0:
        raise ValueError("Price and quantity must be non-negative")
    return round(unit_price * quantity, 2)


def format_receipt(order_id: str, total: float) -> str:
    return f"Order {order_id}: ${total:.2f}"
