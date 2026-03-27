from typing import Any, Tuple, Iterator, Optional
from threading import Lock

class Node:
    def __init__(self, key: str, value: Any):
        self.key = key
        self.value = value
        self.prev: Optional['Node'] = None
        self.next: Optional['Node'] = None

class LRUCache:
    def __init__(self, capacity: int = 128):
        self.capacity = max(1, capacity)
        self.map = {}
        self.head = Node(None, None)
        self.tail = Node(None, None)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.lock = Lock()

    def _remove(self, node: Node):
        """Remove a node from the doubly linked list."""
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def _add_to_head(self, node: Node):
        """Add a node to the front of the doubly linked list."""
        first_real_node = self.head.next
        node.next = first_real_node
        node.prev = self.head
        self.head.next = node
        first_real_node.prev = node

    def get(self, key: str) -> Any:
        with self.lock:
            node = self.map.get(key)
            if not node:
                return None
            # Move the accessed node to the head of the doubly linked list (MRU)
            self._remove(node)
            self._add_to_head(node)
            return node.value

    def put(self, key: str, value: Any) -> None:
        with self.lock:
            if key in self.map:
                # Update the node's value and move it to the head
                node = self.map[key]
                node.value = value
                self._remove(node)
                self._add_to_head(node)
            else:
                # Create a new node
                new_node = Node(key, value)
                self.map[key] = new_node
                self._add_to_head(new_node)

                # If the cache exceeds the capacity, remove the LRU item
                if len(self.map) > self.capacity:
                    tail_prev = self.tail.prev
                    self._remove(tail_prev)
                    del self.map[tail_prev.key]

    def __iter__(self) -> Iterator[Tuple[str, Any]]:
        # Start from the least recently used item
        current = self.tail.prev
        while current != self.head:
            yield (current.key, current.value)
            current = current.prev