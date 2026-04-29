import pytest
from calculator import calculate_simple_interest, calculate_compound_interest, calculate_tax

def test_simple_interest():
    assert calculate_simple_interest(1000, 5, 2) == 100.0
    assert calculate_simple_interest(500, 10, 1) == 50.0
    assert calculate_simple_interest(0, 5, 2) == 0.0
    with pytest.raises(ValueError, match="Аргументы должны быть неотрицательными"):
        calculate_simple_interest(-100, 5, 2)

def test_compound_interest():
    assert calculate_compound_interest(1000, 10, 2, 1) == pytest.approx(1210.0)
    assert calculate_compound_interest(1000, 10, 1, 2) == pytest.approx(1102.50)
    assert calculate_compound_interest(0, 10, 2) == 0.0
    
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 10, 2, n=0)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, -5, 2)

def test_calculate_tax():
    assert calculate_tax(1000, 13) == 130.0
    assert calculate_tax(5000, 20) == 1000.0
    assert calculate_tax(1000, 0) == 0.0
    assert calculate_tax(0, 13) == 0.0
    
    with pytest.raises(ValueError, match="Налоговая ставка должна быть от 0 до 100"):
        calculate_tax(1000, 101)
    with pytest.raises(ValueError, match="Налоговая ставка должна быть от 0 до 100"):
        calculate_tax(1000, -1)