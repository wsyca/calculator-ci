from calculator import add, subtract, multiply, divide


def test_add_positive():
    assert add(2, 3) == 5


def test_subtract_positive():
    assert subtract(10, 4) == 6


def test_multiply_positive():
    assert multiply(3, 4) == 12


def test_divide_positive():
    assert divide(10, 2) == 5
