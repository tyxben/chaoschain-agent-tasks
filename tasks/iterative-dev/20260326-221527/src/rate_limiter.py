import time
import threading
from collections import defaultdict

class RateLimiter:
    def __init__(self, max_requests=100, window_seconds=60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = defaultdict(list)
        self.lock = threading.Lock()

    def allow(self, key: str) -> bool:
        with self.lock:
            now = time.time()
            window_start = now - self.window_seconds
            # Remove timestamps that are outside the current window
            self.requests[key] = [timestamp for timestamp in self.requests[key] if timestamp > window_start]

            if len(self.requests[key]) < self.max_requests:
                self.requests[key].append(now)
                return True
            return False

    def remaining(self, key: str) -> int:
        with self.lock:
            now = time.time()
            window_start = now - self.window_seconds
            self.requests[key] = [timestamp for timestamp in self.requests[key] if timestamp > window_start]

            return max(0, self.max_requests - len(self.requests[key]))