import threading

class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, max_capacity=128):
        self.max_capacity = max_capacity
        self.cache = {}
        self.head = Node(None, None)
        self.tail = Node(None, None)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.lock = threading.Lock()

    def _remove(self, node):
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def _add_to_head(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        with self.lock:
            if key in self.cache:
                node = self.cache[key]
                self._remove(node)
                self._add_to_head(node)
                return node.value
            return None

    def put(self, key, value):
        with self.lock:
            if key in self.cache:
                node = self.cache[key]
                self._remove(node)
                node.value = value
            else:
                if len(self.cache) >= self.max_capacity:
                    lru_node = self.tail.prev
                    self._remove(lru_node)
                    del self.cache[lru_node.key]
                node = Node(key, value)
                self.cache[key] = node
            self._add_to_head(node)

    def __iter__(self):
        current = self.tail.prev
        while current != self.head:
            yield (current.key, current.value)
            current = current.prev