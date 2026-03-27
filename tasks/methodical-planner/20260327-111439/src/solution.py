import threading
from typing import Any, Iterator, Tuple

class Node:
    def __init__(self, key: str, value: Any):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int = 128):
        if capacity <= 0:
            raise ValueError("Capacity must be a positive integer.")
        
        self.capacity = capacity
        self.cache = {}
        self.head = Node(None, None)  # Dummy head
        self.tail = Node(None, None)  # Dummy tail
        self.head.next = self.tail
        self.tail.prev = self.head
        self.lock = threading.Lock()

    def _remove(self, node: Node):
        """Remove an existing node from the linked list."""
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def _add(self, node: Node):
        """Add node right after head."""
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def _move_to_front(self, node: Node):
        """Move certain node in between to the head."""
        self._remove(node)
        self._add(node)

    def _evict(self):
        """Remove the least recently used (tail.prev) node."""
        node_to_remove = self.tail.prev
        if node_to_remove is not self.head:
            self._remove(node_to_remove)
            del self.cache[node_to_remove.key]

    def get(self, key: str) -> Any:
        with self.lock:
            node = self.cache.get(key)
            if node is None:
                return None
            self._move_to_front(node)
            return node.value

    def put(self, key: str, value: Any):
        with self.lock:
            node = self.cache.get(key)
            if node:
                node.value = value
                self._move_to_front(node)
            else:
                new_node = Node(key, value)
                self.cache[key] = new_node
                self._add(new_node)

                if len(self.cache) > self.capacity:
                    self._evict()

    def __iter__(self) -> Iterator[Tuple[str, Any]]:
        current = self.head.next
        while current and current.next:
            yield (current.key, current.value)
            current = current.next