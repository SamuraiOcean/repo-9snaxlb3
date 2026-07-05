"""Tests for stringlib.validation module."""

import pytest

from src.stringlib.validation import is_email, is_palindrome, is_numeric, contains_only


class TestIsEmail:
    def test_valid_email(self):
        assert is_email("user@example.com") is True

    def test_valid_email_with_dots(self):
        assert is_email("first.last@example.co.uk") is True

    def test_valid_email_with_plus(self):
        assert is_email("user+tag@gmail.com") is True

    def test_missing_at(self):
        assert is_email("userexample.com") is False

    def test_missing_domain(self):
        assert is_email("user@") is False

    def test_missing_tld(self):
        assert is_email("user@example") is False

    def test_empty_string(self):
        assert is_email("") is False

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="must be a string"):
            is_email(123)


class TestIsPalindrome:
    def test_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_case_insensitive(self):
        assert is_palindrome("Racecar", ignore_case=True) is True

    def test_case_sensitive(self):
        assert is_palindrome("Racecar", ignore_case=False) is False

    def test_with_spaces(self):
        assert is_palindrome("a man a plan a canal panama") is True

    def test_without_ignoring_spaces(self):
        assert is_palindrome("race car", ignore_spaces=False) is False

    def test_empty_string(self):
        assert is_palindrome("") is True

    def test_single_char(self):
        assert is_palindrome("x") is True

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="must be a string"):
            is_palindrome(123)


class TestIsNumeric:
    def test_integer(self):
        assert is_numeric("42") is True

    def test_negative(self):
        assert is_numeric("-3.14") is True

    def test_float(self):
        assert is_numeric("3.14") is True

    def test_scientific_notation(self):
        assert is_numeric("1e10") is True

    def test_not_numeric(self):
        assert is_numeric("abc") is False

    def test_empty_string(self):
        assert is_numeric("") is False

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="must be a string"):
            is_numeric(123)


class TestContainsOnly:
    def test_valid(self):
        assert contains_only("aab", "abc") is True

    def test_invalid(self):
        assert contains_only("abd", "abc") is False

    def test_empty_string(self):
        assert contains_only("", "abc") is True

    def test_digits_only(self):
        assert contains_only("12345", "0123456789") is True

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="must be strings"):
            contains_only(123, "abc")
