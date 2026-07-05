"""Tests for datastructures.queue module."""

import pytest

from src.datastructures.queue import Queue


class TestQueue:
    def test_new_queue_is_empty(self):
        q = Queue()
        assert q.is_empty()
        assert q.size() == 0

    def test_enqueue_and_dequeue(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.dequeue() == 1
        assert q.dequeue() == 2
        assert q.dequeue() == 3

    def test_front(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        assert q.front() == "a"
        assert q.size() == 2

    def test_rear(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        assert q.rear() == "b"

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.dequeue()

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.front()

    def test_rear_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.rear()

    def test_maxsize(self):
        q = Queue(maxsize=2)
        q.enqueue(1)
        q.enqueue(2)
        assert q.is_full()
        with pytest.raises(OverflowError, match="full"):
            q.enqueue(3)

    def test_is_full_unlimited(self):
        q = Queue()
        q.enqueue(1)
        assert not q.is_full()

    def test_clear(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.clear()
        assert q.is_empty()

    def test_contains(self):
        q = Queue()
        q.enqueue(10)
        q.enqueue(20)
        assert 10 in q
        assert 30 not in q

    def test_len(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert len(q) == 2

    def test_repr(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert repr(q) == "Queue([1, 2])"
