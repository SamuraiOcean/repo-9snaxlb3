"""Tests for datastructures.stack module."""

import pytest

from src.datastructures.stack import Stack


class TestStack:
    def test_new_stack_is_empty(self):
        s = Stack()
        assert s.is_empty()
        assert s.size() == 0

    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert s.pop() == 3
        assert s.pop() == 2
        assert s.pop() == 1

    def test_peek(self):
        s = Stack()
        s.push("a")
        s.push("b")
        assert s.peek() == "b"
        assert s.size() == 2

    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty stack"):
            s.pop()

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty stack"):
            s.peek()

    def test_size(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.size() == 2
        assert len(s) == 2

    def test_clear(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.clear()
        assert s.is_empty()

    def test_contains(self):
        s = Stack()
        s.push(10)
        s.push(20)
        assert 10 in s
        assert 30 not in s

    def test_repr(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert repr(s) == "Stack([1, 2])"
