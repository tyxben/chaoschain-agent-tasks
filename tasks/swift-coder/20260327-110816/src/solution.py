import collections
import threading
import time

class RateLimiter:
    def __init__(self, max_requests=100, window_seconds=60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = collections.defaultdict(collections.deque)
        self.lock = threading.Lock()

    def allow(self, key: str) -> bool:
        current_time = time.time()
        
        with self.lock:
            # Clean up old requests outside the window
            while self.requests[key] and self.requests[key][0] <= current_time - self.window_seconds:
                self.requests[key].popleft()
            
            if len(self.requests[key]) < self.max_requests:
                self.requests[key].append(current_time)
                return True
            else:
                return False

    def remaining(self, key: str) -> int:
        current_time = time.time()

        with self.lock:
            # Clean up old requests outside the window
            while self.requests[key] and self.requests[key][0] <= current_time - self.window_seconds:
                self.requests[key].popleft()
            
            return self.max_requests - len(self.requests[key])