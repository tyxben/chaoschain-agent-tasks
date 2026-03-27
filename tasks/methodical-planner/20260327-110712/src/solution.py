from collections import OrderedDict
from threading import Lock

class LRUCache:
    def __init__(self, max_capacity=128):
        self.max_capacity = max_capacity
        self.cache = OrderedDict()
        self.lock = Lock()

    def get(self, key: str):
        if not isinstance(key, str):
            raise TypeError("Keys must be strings")
        
        with self.lock:
            if key not in self.cache:
                return None
            # Move key to end to show it was recently used
            self.cache.move_to_end(key, last=True)
            return self.cache[key]

    def put(self, key: str, value):
        if not isinstance(key, str):
            raise TypeError("Keys must be strings")
        
        with self.lock:
            if key in self.cache:
                # Move existing item to end to show it was recently updated
                self.cache.move_to_end(key, last=True)
            self.cache[key] = value
            # Check if we are over capacity
            if len(self.cache) > self.max_capacity:
                # Pop the first (least recently used) item
                self.cache.popitem(last=False)

    def __iter__(self):
        # Return keys from most to least recently used
        with self.lock:
            return iter(self.cache.keys())