import pytest

from calculator import add, multiply, divide


def test_add():
    assert add(2, 3) == 5


def test_multiply():
    assert multiply(3, 4) == 12


def test_divide():
    assert divide(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

def test_success_rate():
    from calculator import success_rate

    assert success_rate(80, 100) == 80

def test_success_rate_zero_total():
    from calculator import success_rate

    with pytest.raises(ValueError):
        success_rate(0, 0)