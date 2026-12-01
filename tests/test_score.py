"""Unit tests for loan calculations and Indian currency formatting."""

import pytest

from credsbanking.score import _inr, emi


@pytest.mark.parametrize(
    "principal, annual_rate_pct, months, expected",
    [
        # Zero interest rate: straight equal split
        (100000.0, 0.0, 10, 10000.0),
        (50000.0, 0.0, 5, 10000.0),
        (1200.0, 0.0, 12, 100.0),
        # Non-positive principal: returns 0.0
        (0.0, 10.0, 12, 0.0),
        (-10000.0, 12.0, 12, 0.0),
        (-1.0, 0.0, 6, 0.0),
        # Non-positive tenure: returns 0.0
        (100000.0, 10.0, 0, 0.0),
        (50000.0, 8.5, -6, 0.0),
        (10000.0, 0.0, -1, 0.0),
        # Both non-positive
        (0.0, 0.0, 0, 0.0),
        (-50000.0, 10.0, -12, 0.0),
    ],
)
def test_emi_special_cases(principal, annual_rate_pct, months, expected):
    """Test emi() handles zero interest and non-positive inputs without raising."""
    assert emi(principal, annual_rate_pct, months) == pytest.approx(expected, rel=1e-6)


def test_emi_bank_calculator_benchmark():
    """Verify emi() against standard bank loan EMI calculators.

    Benchmarks:
    1. Principal: 1,00,000 INR, 12.0% annual interest, 12 months tenure.
       Standard bank formula: E = P * r * (1+r)^n / ((1+r)^n - 1)
       r = 12 / 12 / 100 = 0.01; n = 12 -> EMI = 8,884.88 INR (SBI / HDFC benchmark).
    2. Principal: 50,000 INR, 5.0% annual interest (PM Vishwakarma Scheme), 18 months.
       r = 5 / 12 / 100 = 0.0041667; n = 18 -> EMI = 2,889.03 INR.
    """
    # 1 Lakh at 12% for 1 year
    emi_1 = emi(100000.0, 12.0, 12)
    assert round(emi_1, 2) == 8884.88

    # 50k at 5% for 18 months
    emi_2 = emi(50000.0, 5.0, 18)
    assert round(emi_2, 2) == 2889.03


@pytest.mark.parametrize(
    "amount, expected",
    [
        (0, "₹0"),
        (5, "₹5"),
        (99, "₹99"),
        (100, "₹100"),
        (999, "₹999"),
        (1000, "₹1,000"),
        (10000, "₹10,000"),
        (100000, "₹1,00,000"),        # 1 Lakh
        (1234567, "₹12,34,567"),
        (10000000, "₹1,00,00,000"),    # 1 Crore
        (-500, "-₹500"),
        (-100000, "-₹1,00,000"),
        (-1234567, "-₹12,34,567"),
    ],
)
def test_inr_formatting_edge_cases(amount, expected):
    """Verify Indian currency grouping format for single, multi-lakh, crore and negative values."""
    assert _inr(amount) == expected
