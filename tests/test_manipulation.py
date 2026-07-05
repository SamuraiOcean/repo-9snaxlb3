"""Tests for stringlib.manipulation module."""

import pytest

from src.stringlib.manipulation import reverse, capitalize_words, truncate, pad_string


class TestReverse:
    def test_basic(self):
        assert reverse("hello") == "olleh"

    def test_empty_string(self):
        assert reverse("") == ""

    def test_palindrome(self):
        assert reverse("racecar") == "racecar"

    def test_single_char(self):
        assert reverse("x") == "x"

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="must be a string"):
            reverse(123)


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_empty_string(self):
        assert capitalize_words("") == ""

    def test_multiple_spaces(self):
        assert capitalize_words("hello  world") == "Hello  World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="must be a string"):
            capitalize_words(42)


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_truncation_with_default_suffix(self):
        assert truncate("hello world", 8) == "hello..."

    def test_custom_suffix(self):
        assert truncate("hello world", 7, suffix="~") == "hello ~"

    def test_max_length_too_short_raises(self):
        with pytest.raises(ValueError, match="max_length"):
            truncate("hello", 2, suffix="...")

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="must be a string"):
            truncate(123, 5)


class TestPadString:
    def test_left_align(self):
        assert pad_string("hi", 5, align="left") == "hi   "

    def test_right_align(self):
        assert pad_string("hi", 5, align="right") == "   hi"

    def test_center_align(self):
        assert pad_string("hi", 6, align="center") == "  hi  "

    def test_center_align_odd(self):
        assert pad_string("hi", 5, align="center") == " hi  "

    def test_custom_fill_char(self):
        assert pad_string("hi", 5, fill_char="*", align="left") == "hi***"

    def test_no_padding_needed(self):
        assert pad_string("hello", 3, align="left") == "hello"

    def test_invalid_align_raises(self):
        with pytest.raises(ValueError, match="align"):
            pad_string("hi", 5, align="top")

    def test_multi_char_fill_raises(self):
        with pytest.raises(ValueError, match="fill_char"):
            pad_string("hi", 5, fill_char="ab")

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="must be a string"):
            pad_string(123, 5)
