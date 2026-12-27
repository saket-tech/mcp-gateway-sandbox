from sandbox_gateway_demo import apply_promo_discount, calculate_subtotal, format_receipt


def test_calculate_subtotal():
    assert calculate_subtotal(19.99, 2) == 39.98


def test_apply_promo_discount():
    assert apply_promo_discount(100.0, 15.0) == 85.0


def test_format_receipt():
    assert format_receipt("ORD-101", 85.0) == "Order ORD-101: USD 85.00"
