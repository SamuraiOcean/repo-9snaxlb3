"""Singly linked list implementation."""


class Node:
    """A node in the linked list."""

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """A singly linked list data structure."""

    def __init__(self):
        self._head = None
        self._size = 0

    def append(self, data):
        """Add an element to the end of the list."""
        new_node = Node(data)
        if self._head is None:
            self._head = new_node
        else:
            current = self._head
            while current.next:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, data):
        """Add an element to the beginning of the list."""
        new_node = Node(data)
        new_node.next = self._head
        self._head = new_node
        self._size += 1

    def delete(self, data):
        """Delete the first occurrence of data.

        Raises:
            ValueError: If data is not found.
        """
        if self._head is None:
            raise ValueError(f"{data} not found in list")
        if self._head.data == data:
            self._head = self._head.next
            self._size -= 1
            return
        current = self._head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return
            current = current.next
        raise ValueError(f"{data} not found in list")

    def find(self, data):
        """Find the index of the first occurrence of data.

        Returns:
            The index if found, -1 otherwise.
        """
        current = self._head
        index = 0
        while current:
            if current.data == data:
                return index
            current = current.next
            index += 1
        return -1

    def get(self, index):
        """Get the element at the given index.

        Raises:
            IndexError: If index is out of range.
        """
        if index < 0 or index >= self._size:
            raise IndexError("Index out of range")
        current = self._head
        for _ in range(index):
            current = current.next
        return current.data

    def insert(self, index, data):
        """Insert data at the given index.

        Raises:
            IndexError: If index is out of range.
        """
        if index < 0 or index > self._size:
            raise IndexError("Index out of range")
        if index == 0:
            self.prepend(data)
            return
        new_node = Node(data)
        current = self._head
        for _ in range(index - 1):
            current = current.next
        new_node.next = current.next
        current.next = new_node
        self._size += 1

    def reverse(self):
        """Reverse the linked list in place."""
        prev = None
        current = self._head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self._head = prev

    def to_list(self):
        """Convert the linked list to a Python list."""
        result = []
        current = self._head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def is_empty(self):
        """Return True if the list is empty."""
        return self._size == 0

    def size(self):
        """Return the number of elements."""
        return self._size

    def __len__(self):
        return self._size

    def __repr__(self):
        return f"LinkedList({self.to_list()})"

    def __contains__(self, data):
        return self.find(data) != -1
