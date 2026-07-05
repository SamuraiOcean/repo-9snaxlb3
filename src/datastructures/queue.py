"""Queue data structure implementation."""

from collections import deque


class Queue:
    """A first-in, first-out (FIFO) data structure."""

    def __init__(self, maxsize=None):
        """Initialize the queue.

        Args:
            maxsize: Optional maximum size. None means unlimited.
        """
        self._items = deque()
        self._maxsize = maxsize

    def enqueue(self, item):
        """Add an item to the back of the queue.

        Raises:
            OverflowError: If queue is full (maxsize reached).
        """
        if self._maxsize is not None and len(self._items) >= self._maxsize:
            raise OverflowError("Queue is full")
        self._items.append(item)

    def dequeue(self):
        """Remove and return the front item.

        Raises:
            IndexError: If the queue is empty.
        """
        if self.is_empty():
            raise IndexError("Cannot dequeue from an empty queue")
        return self._items.popleft()

    def front(self):
        """Return the front item without removing it.

        Raises:
            IndexError: If the queue is empty.
        """
        if self.is_empty():
            raise IndexError("Cannot peek at an empty queue")
        return self._items[0]

    def rear(self):
        """Return the rear item without removing it.

        Raises:
            IndexError: If the queue is empty.
        """
        if self.is_empty():
            raise IndexError("Cannot peek at an empty queue")
        return self._items[-1]

    def is_empty(self):
        """Return True if the queue is empty."""
        return len(self._items) == 0

    def is_full(self):
        """Return True if the queue is at capacity."""
        if self._maxsize is None:
            return False
        return len(self._items) >= self._maxsize

    def size(self):
        """Return the number of items in the queue."""
        return len(self._items)

    def clear(self):
        """Remove all items from the queue."""
        self._items.clear()

    def __repr__(self):
        return f"Queue({list(self._items)})"

    def __len__(self):
        return len(self._items)

    def __contains__(self, item):
        return item in self._items
