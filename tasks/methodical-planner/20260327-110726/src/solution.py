import time
import threading
from collections import deque
from typing import Dict


class RateLimiter:
    def __init__(self, max_requests: int = 100, window_seconds: int = 60):
        if max_requests < 1 or window_seconds < 1:
            raise ValueError("max_requests and window_seconds must be positive")
        self.max_requests = max_requests
        self.window_seconds = window_seconds

        # Holds the logs of requests for each key
        self._logs: Dict[str, deque[float]] = {}
        self._lock = threading.Lock()

    def allow(self, key: str) -> bool:
        if not key:
            raise ValueError("Key must be a non-empty string")

        now = time.monotonic()

        with self._lock:
            if key not in self._logs:
                self._logs[key] = deque()

            log = self._logs[key]

            # Remove expired requests
            while log and log[0] <= now - self.window_seconds:
                log.popleft()

            if len(log) < self.max_requests:
                log.append(now)
                return True
            else:
                return False

    def remaining(self, key: str) -> int:
        if not key:
            raise ValueError("Key must be a non-empty string")

        now = time.monotonic()

        with self._lock:
            if key not in self._logs:
                return self.max_requests

            log = self._logs[key]

            # Remove expired requests
            while log and log[0] <= now - self.window_seconds:
                log.popleft()

            return max(0, self.max_requests - len(log))