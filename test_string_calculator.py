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
    
    def test_two_comma_separated_numbers_return_sum(self):
        """TC-003: Two comma-separated numbers should return their sum"""
        calculator = StringCalculator()
        assert calculator.add("1,5") == 6
    
    def test_multiple_comma_separated_numbers_return_sum(self):
        """TC-004: Multiple comma-separated numbers should return their sum"""
        calculator = StringCalculator()
        assert calculator.add("1,2,3,4,5") == 15
    
    def test_newlines_as_delimiters(self):
        """TC-005: Newlines should be handled as delimiters"""
        calculator = StringCalculator()
        assert calculator.add("1\n2,3") == 6
    
    def test_custom_delimiter(self):
        """TC-006: Custom delimiter with // syntax should work"""
        calculator = StringCalculator()
        assert calculator.add("//;\n1;2") == 3
    
    def test_custom_delimiter_with_multiple_numbers(self):
        """TC-007: Custom delimiter should work with multiple numbers"""
        calculator = StringCalculator()
        assert calculator.add("//|\n1|2|3|4") == 10
    
    def test_custom_delimiter_with_newlines(self):
        """TC-008: Custom delimiter should work with newlines"""
        calculator = StringCalculator()
        assert calculator.add("//;\n1;2\n3") == 6
    
    def test_single_negative_number_throws_exception(self):
        """TC-009: Single negative number should throw exception"""
        calculator = StringCalculator()
        with pytest.raises(ValueError, match="negative numbers not allowed -1"):
            calculator.add("-1")
    
    def test_multiple_negative_numbers_throws_exception(self):
        """TC-010: Multiple negative numbers should throw exception with all negatives"""
        calculator = StringCalculator()
        with pytest.raises(ValueError, match="negative numbers not allowed -1,-2,-3"):
            calculator.add("-1,-2,-3")
    
    def test_mixed_positive_and_negative_numbers_throws_exception(self):
        """TC-011: Mixed positive and negative numbers should throw exception"""
        calculator = StringCalculator()
        with pytest.raises(ValueError, match="negative numbers not allowed -2,-4"):
            calculator.add("1,-2,3,-4,5")
    
    def test_zero_values_handled_correctly(self):
        """TC-012: Zero values should be handled correctly"""
        calculator = StringCalculator()
        assert calculator.add("0,0,0") == 0
        assert calculator.add("1,0,2") == 3
    
    def test_large_numbers_handled_correctly(self):
        """TC-013: Large numbers should be handled correctly"""
        calculator = StringCalculator()
        assert calculator.add("1000,2000,3000") == 6000
        assert calculator.add("999999,1") == 1000000 