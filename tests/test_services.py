import pytest
from services import calculate_total_price

def test_calculate_total_price_correct():
    assert calculate_total_price(10.0, 3) == 30.0

def test_calculate_total_price_invalid_quantity():
    with pytest.raises(ValueError, match="Ilość musi być większa niż 0"):
        calculate_total_price(15.0, 0)