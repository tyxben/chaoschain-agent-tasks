import threading
from collections import deque
from time import time

class RateLimiter:
    def __init__(self, max_requests=100, window_seconds=60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.data = {}
        self.lock = threading.Lock()

    def allow(self, key: str) -> bool:
        current_time = time()
        with self.lock:
            if key not in self.data:
                self.data[key] = deque()
            
            self._clear_expired_requests(self.data[key], current_time)
            
            if len(self.data[key]) < self.max_requests:
                self.data[key].append(current_time)
                return True
            
            return False
    
    def remaining(self, key: str) -> int:
        current_time = time()
        with self.lock:
            if key not in self.data:
                return self.max_requests
            
            self._clear_expired_requests(self.data[key], current_time)
            return max(0, self.max_requests - len(self.data[key]))

    def _clear_expired_requests(self, queue: deque, current_time: float):
        while queue and (current_time - queue[0] > self.window_seconds):
            queue.popleft()