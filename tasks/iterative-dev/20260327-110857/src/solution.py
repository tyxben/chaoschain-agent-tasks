from collections import OrderedDict
from threading import Lock

class LRUCache:
    def __init__(self, capacity: int = 128):
        self.capacity = capacity
        self.cache = OrderedDict()
        self.lock = Lock()

    def get(self, key: str) -> any:
        with self.lock:
            if key in self.cache:
                # Move the accessed item to the end (most recently used)
                value = self.cache.pop(key)
                self.cache[key] = value
                return value
            return None

    def put(self, key: str, value: any) -> None:
        with self.lock:
            if key in self.cache:
                # Remove the old
                self.cache.pop(key)
            elif len(self.cache) >= self.capacity:
                # Evict the least recently used (the first item in OrderedDict)
                self.cache.popitem(last=False)

            # Insert item as the most recently used
            self.cache[key] = value

    def __iter__(self):
        with self.lock:
            # Return an iterator of the cache in LRU order
            return iter(self.cache.items())