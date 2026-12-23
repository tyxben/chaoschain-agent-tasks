import threading
import time

class RateLimiter:
    def __init__(self, max_requests=100, window_seconds=60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = {}
        self.lock = threading.Lock()

    def _cleanup_old_requests(self, key):
        current_time = time.time()
        self.requests[key] = [timestamp for timestamp in self.requests.get(key, [])
                              if current_time - timestamp < self.window_seconds]

    def allow(self, key: str) -> bool:
        with self.lock:
            self._cleanup_old_requests(key)
            if len(self.requests.get(key, [])) < self.max_requests:
                self.requests.setdefault(key, []).append(time.time())
                return True
            return False

    def remaining(self, key: str) -> int:
        with self.lock:
            self._cleanup_old_requests(key)
            return max(0, self.max_requests - len(self.requests.get(key, [])))