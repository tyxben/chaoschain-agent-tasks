import time
from threading import Lock
from collections import defaultdict, deque

class RateLimiter:
    def __init__(self, max_requests=100, window_seconds=60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = defaultdict(deque)
        self.lock = Lock()

    def _current_time(self):
        return int(time.time())

    def _cleanup_old_requests(self, key):
        current_time = self._current_time()
        window_start = current_time - self.window_seconds
        while self.requests[key] and self.requests[key][0] < window_start:
            self.requests[key].popleft()

    def allow(self, key: str) -> bool:
        with self.lock:
            self._cleanup_old_requests(key)
            if len(self.requests[key]) < self.max_requests:
                self.requests[key].append(self._current_time())
                return True
            return False

    def remaining(self, key: str) -> int:
        with self.lock:
            self._cleanup_old_requests(key)
            return self.max_requests - len(self.requests[key])