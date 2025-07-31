import pytest
from string_calculator import StringCalculator


class TestStringCalculator:
    """Test cases for String Calculator TDD Kata"""
    
    def test_empty_string_returns_zero(self):
        """TC-001: Empty string should return 0"""
        calculator = StringCalculator()
        assert calculator.add("") == 0
    
    def test_single_number_returns_that_number(self):
        """TC-002: Single number should return that number"""
        calculator = StringCalculator()
        assert calculator.add("1") == 1 