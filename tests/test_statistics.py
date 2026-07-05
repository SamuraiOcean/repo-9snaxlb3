"""Tests for mathlib.statistics module."""

import pytest

from src.mathlib.statistics import mean, median, mode, standard_deviation


class TestMean:
    def test_single_value(self):
        assert mean([5]) == 5.0

    def test_positive_numbers(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_negative_numbers(self):
        assert mean([-1, -2, -3]) == -2.0

    def test_mixed_numbers(self):
        assert mean([-1, 0, 1]) == 0.0

    def test_floats(self):
        assert mean([1.5, 2.5, 3.5]) == 2.5

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty dataset"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 5]) == 3

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_element(self):
        assert median([7]) == 7

    def test_unsorted_input(self):
        assert median([5, 1, 3]) == 3

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty dataset"):
            median([])

    def test_negative_numbers(self):
        assert median([-5, -1, -3]) == -3


class TestMode:
    def test_single_mode(self):
        assert mode([1, 2, 2, 3]) == 2

    def test_multiple_modes_returns_smallest(self):
        assert mode([1, 1, 2, 2, 3]) == 1

    def test_all_same(self):
        assert mode([5, 5, 5]) == 5

    def test_single_element(self):
        assert mode([42]) == 42

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty dataset"):
            mode([])


class TestStandardDeviation:
    def test_uniform_data(self):
        assert standard_deviation([5, 5, 5, 5]) == 0.0

    def test_known_values(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 2.0) < 0.01

    def test_single_value(self):
        assert standard_deviation([10]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty dataset"):
            standard_deviation([])
