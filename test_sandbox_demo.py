from sandbox_gateway_demo import calculate_subtotal, format_receipt


def test_calculate_subtotal():
    assert calculate_subtotal(19.99, 2) == 39.98


def test_format_receipt():
    assert format_receipt("ORD-101", 39.98) == "Order ORD-101: $39.98"
