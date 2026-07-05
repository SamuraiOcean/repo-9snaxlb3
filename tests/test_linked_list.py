"""Tests for datastructures.linked_list module."""

import pytest

from src.datastructures.linked_list import LinkedList


class TestLinkedList:
    def test_new_list_is_empty(self):
        ll = LinkedList()
        assert ll.is_empty()
        assert ll.size() == 0

    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]
        assert ll.size() == 3

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(1)
        ll.prepend(2)
        ll.prepend(3)
        assert ll.to_list() == [3, 2, 1]

    def test_delete_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(1)
        assert ll.to_list() == [2, 3]

    def test_delete_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(2)
        assert ll.to_list() == [1, 3]

    def test_delete_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(3)
        assert ll.to_list() == [1, 2]

    def test_delete_not_found_raises(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(ValueError, match="not found"):
            ll.delete(99)

    def test_delete_from_empty_raises(self):
        ll = LinkedList()
        with pytest.raises(ValueError, match="not found"):
            ll.delete(1)

    def test_find(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        ll.append(30)
        assert ll.find(20) == 1
        assert ll.find(99) == -1

    def test_get(self):
        ll = LinkedList()
        ll.append("a")
        ll.append("b")
        ll.append("c")
        assert ll.get(0) == "a"
        assert ll.get(1) == "b"
        assert ll.get(2) == "c"

    def test_get_out_of_range_raises(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(IndexError, match="out of range"):
            ll.get(5)
        with pytest.raises(IndexError, match="out of range"):
            ll.get(-1)

    def test_insert_at_beginning(self):
        ll = LinkedList()
        ll.append(2)
        ll.append(3)
        ll.insert(0, 1)
        assert ll.to_list() == [1, 2, 3]

    def test_insert_at_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(3)
        ll.insert(1, 2)
        assert ll.to_list() == [1, 2, 3]

    def test_insert_at_end(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.insert(2, 3)
        assert ll.to_list() == [1, 2, 3]

    def test_insert_out_of_range_raises(self):
        ll = LinkedList()
        with pytest.raises(IndexError, match="out of range"):
            ll.insert(5, 1)
        with pytest.raises(IndexError, match="out of range"):
            ll.insert(-1, 1)

    def test_reverse(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.reverse()
        assert ll.to_list() == [3, 2, 1]

    def test_reverse_empty(self):
        ll = LinkedList()
        ll.reverse()
        assert ll.to_list() == []

    def test_reverse_single(self):
        ll = LinkedList()
        ll.append(1)
        ll.reverse()
        assert ll.to_list() == [1]

    def test_contains(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert 1 in ll
        assert 3 not in ll

    def test_len(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert len(ll) == 2

    def test_repr(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert repr(ll) == "LinkedList([1, 2])"
