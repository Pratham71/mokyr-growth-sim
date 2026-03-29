from src.utils import clamp_stock


def test_clamp_stock_limits_values_to_zero_through_five():
    assert clamp_stock(-3) == 0
    assert clamp_stock(2) == 2
    assert clamp_stock(9) == 5
