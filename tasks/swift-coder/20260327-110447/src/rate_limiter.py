import time
from collections import deque
from threading import Lock

class RateLimiter:
    def __init__(self, max_requests=100, window_seconds=60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = {}
        self.lock = Lock()

    def allow(self, key: str) -> bool:
        with self.lock:
            current_time = time.time()
            if key not in self.requests:
                self.requests[key] = deque()

            # Remove outdated timestamps
            while self.requests[key] and self.requests[key][0] <= current_time - self.window_seconds:
                self.requests[key].popleft()

            if len(self.requests[key]) < self.max_requests:
                self.requests[key].append(current_time)
                return True
            else:
                return False

    def remaining(self, key: str) -> int:
        with self.lock:
            current_time = time.time()
            if key not in self.requests:
                return self.max_requests

            # Remove outdated timestamps
            while self.requests[key] and self.requests[key][0] <= current_time - self.window_seconds:
                self.requests[key].popleft()

            return self.max_requests - len(self.requests[key])