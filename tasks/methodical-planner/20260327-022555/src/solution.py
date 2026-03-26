import time
from collections import deque
from threading import Lock

class RateLimiter:
    def __init__(self, max_requests: int = 100, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = {}
        self.lock = Lock()

    def allow(self, key: str) -> bool:
        current_time = time.time()
        with self.lock:
            if key not in self.requests:
                self.requests[key] = deque()

            # If window_seconds is zero, treat it as an infinite window
            if self.window_seconds == 0:
                if len(self.requests[key]) < self.max_requests:
                    self.requests[key].append(current_time)
                    return True
                else:
                    return False

            # Cleanup expired timestamps
            while self.requests[key] and current_time - self.requests[key][0] > self.window_seconds:
                self.requests[key].popleft()

            if len(self.requests[key]) < self.max_requests:
                self.requests[key].append(current_time)
                return True
            else:
                return False

    def remaining(self, key: str) -> int:
        current_time = time.time()
        with self.lock:
            if key not in self.requests:
                return self.max_requests

            # If window_seconds is zero, remaining is just max_requests minus the current request count
            if self.window_seconds == 0:
                return max(0, self.max_requests - len(self.requests[key]))

            # Cleanup expired timestamps
            while self.requests[key] and current_time - self.requests[key][0] > self.window_seconds:
                self.requests[key].popleft()

            return max(0, self.max_requests - len(self.requests[key]))