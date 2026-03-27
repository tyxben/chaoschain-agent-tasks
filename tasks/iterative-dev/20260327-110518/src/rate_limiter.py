import threading
import time
from collections import deque
from typing import Deque, Dict

class RateLimiter:
    def __init__(self, max_requests: int = 100, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.request_log: Dict[str, Deque[float]] = {}
        self.lock = threading.Lock()

    def allow(self, key: str) -> bool:
        current_time = time.time()
        with self.lock:
            if key not in self.request_log:
                self.request_log[key] = deque()

            window_start_time = current_time - self.window_seconds

            # Remove outdated requests
            while self.request_log[key] and self.request_log[key][0] < window_start_time:
                self.request_log[key].popleft()

            if len(self.request_log[key]) < self.max_requests:
                self.request_log[key].append(current_time)
                return True
            else:
                return False

    def remaining(self, key: str) -> int:
        current_time = time.time()
        with self.lock:
            if key not in self.request_log:
                return self.max_requests

            window_start_time = current_time - self.window_seconds

            # Remove outdated requests
            while self.request_log[key] and self.request_log[key][0] < window_start_time:
                self.request_log[key].popleft()

            return max(0, self.max_requests - len(self.request_log[key]))