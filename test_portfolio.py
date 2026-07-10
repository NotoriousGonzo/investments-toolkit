import pytest

from portfolio import compound_interest


def test_compound_interest_basic():
    assert compound_interest(1000, 0.05, 10) == pytest.approx(1628.89, rel=1e-3)


def test_compound_interest_zero_rate():
    assert compound_interest(1000, 0, 5) == 1000
