"""
Unit tests for E-Commerce Return & Refund Explainer Bot
Tests the response guard logic to ensure only valid questions are allowed.
"""

from response_guard import is_question_allowed


def test_return_question():
    """Return-related questions should be allowed"""
    assert is_question_allowed("How can I return a product?") is True


def test_refund_question():
    """Refund-related questions should be allowed"""
    assert is_question_allowed("When will I get my refund?") is True


def test_replacement_question():
    """Replacement-related questions should be allowed"""
    assert is_question_allowed("Can I replace a damaged item?") is True


def test_unrelated_question():
    """Unrelated questions should NOT be allowed"""
    assert is_question_allowed("How do I apply a discount coupon?") is False


def test_empty_question():
    """Empty questions should NOT be allowed"""
    assert is_question_allowed("") is False
