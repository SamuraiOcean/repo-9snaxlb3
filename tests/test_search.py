"""Tests for stringlib.search module."""

import pytest

from src.stringlib.search import (
    find_all,
    count_occurrences,
    longest_common_prefix,
    levenshtein_distance,
)


class TestFindAll:
    def test_basic(self):
        assert find_all("abcabc", "abc") == [0, 3]

    def test_overlapping(self):
        assert find_all("aaa", "aa") == [0, 1]

    def test_not_found(self):
        assert find_all("hello", "xyz") == []

    def test_single_char(self):
        assert find_all("banana", "a") == [1, 3, 5]

    def test_empty_pattern_raises(self):
        with pytest.raises(ValueError, match="empty"):
            find_all("hello", "")

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="must be strings"):
            find_all(123, "a")


class TestCountOccurrences:
    def test_basic(self):
        assert count_occurrences("hello world hello", "hello") == 2

    def test_case_sensitive(self):
        assert count_occurrences("Hello hello", "hello", case_sensitive=True) == 1

    def test_case_insensitive(self):
        assert count_occurrences("Hello hello", "hello", case_sensitive=False) == 2

    def test_not_found(self):
        assert count_occurrences("hello", "xyz") == 0

    def test_empty_pattern_raises(self):
        with pytest.raises(ValueError, match="empty"):
            count_occurrences("hello", "")

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="must be strings"):
            count_occurrences(123, "a")


class TestLongestCommonPrefix:
    def test_basic(self):
        assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"

    def test_no_common_prefix(self):
        assert longest_common_prefix(["dog", "cat", "bird"]) == ""

    def test_all_same(self):
        assert longest_common_prefix(["abc", "abc", "abc"]) == "abc"

    def test_empty_list(self):
        assert longest_common_prefix([]) == ""

    def test_single_string(self):
        assert longest_common_prefix(["hello"]) == "hello"

    def test_empty_string_in_list(self):
        assert longest_common_prefix(["", "abc", "abd"]) == ""

    def test_non_string_element_raises(self):
        with pytest.raises(TypeError, match="must be strings"):
            longest_common_prefix(["abc", 123])


class TestLevenshteinDistance:
    def test_same_strings(self):
        assert levenshtein_distance("hello", "hello") == 0

    def test_one_insertion(self):
        assert levenshtein_distance("cat", "cats") == 1

    def test_one_deletion(self):
        assert levenshtein_distance("cats", "cat") == 1

    def test_one_substitution(self):
        assert levenshtein_distance("cat", "bat") == 1

    def test_empty_strings(self):
        assert levenshtein_distance("", "") == 0

    def test_one_empty(self):
        assert levenshtein_distance("hello", "") == 5

    def test_both_empty(self):
        assert levenshtein_distance("", "") == 0

    def test_completely_different(self):
        assert levenshtein_distance("abc", "xyz") == 3

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="must be strings"):
            levenshtein_distance(123, "abc")
