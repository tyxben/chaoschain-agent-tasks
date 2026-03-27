from threading import Lock
from typing import Any

class Node:
    def __init__(self, key: str, value: Any):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, max_capacity: int = 128):
        self.capacity = max_capacity
        self.cache = {}
        self.head = Node(None, None)  # Head sentinel
        self.tail = Node(None, None)  # Tail sentinel
        self.head.next = self.tail
        self.tail.prev = self.head
        self.lock = Lock()

    def _add_node(self, node: Node):
        """Add new node right after head."""
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def _remove_node(self, node: Node):
        """Remove an existing node from the linked list."""
        prev = node.prev
        new = node.next
        prev.next = new
        new.prev = prev

    def _move_to_head(self, node: Node):
        """Move certain node in between to the head."""
        self._remove_node(node)
        self._add_node(node)

    def _pop_tail(self) -> Node:
        """Pop the current tail node."""
        res = self.tail.prev
        self._remove_node(res)
        return res

    def get(self, key: str) -> Any:
        with self.lock:
            node = self.cache.get(key, None)
            if not node:
                return None
            # Move the accessed node to the head
            self._move_to_head(node)
            return node.value

    def put(self, key: str, value: Any) -> None:
        with self.lock:
            node = self.cache.get(key)
            if node:
                # Update the value
                node.value = value
                self._move_to_head(node)
            else:
                # Add a new node
                new_node = Node(key, value)
                self.cache[key] = new_node
                self._add_node(new_node)

                if len(self.cache) > self.capacity:
                    # Pop the tail
                    tail = self._pop_tail()
                    del self.cache[tail.key]

    def __iter__(self):
        """Iterate over cache items from LRU to MRU."""
        current = self.tail.prev
        while current != self.head:
            yield (current.key, current.value)
            current = current.prev