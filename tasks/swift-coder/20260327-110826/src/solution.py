from typing import Any
import threading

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
        self.head = Node(None, None)
        self.tail = Node(None, None)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.lock = threading.Lock()
    
    def _remove_node(self, node: Node):
        prev = node.prev
        next = node.next
        prev.next, next.prev = next, prev

    def _add_node_to_front(self, node: Node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def _move_to_front(self, node: Node):
        self._remove_node(node)
        self._add_node_to_front(node)

    def _evict_from_tail(self):
        node_to_evict = self.tail.prev
        self._remove_node(node_to_evict)
        del self.cache[node_to_evict.key]

    def get(self, key: str) -> Any:
        with self.lock:
            if key in self.cache:
                node = self.cache[key]
                self._move_to_front(node)
                return node.value
            return None

    def put(self, key: str, value: Any) -> None:
        with self.lock:
            if key in self.cache:
                node = self.cache[key]
                node.value = value
                self._move_to_front(node)
            else:
                if len(self.cache) >= self.capacity:
                    self._evict_from_tail()
                new_node = Node(key, value)
                self.cache[key] = new_node
                self._add_node_to_front(new_node)

    def __iter__(self):
        current = self.head.next
        while current != self.tail:
            yield (current.key, current.value)
            current = current.next