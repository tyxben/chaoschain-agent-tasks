import time
import threading
from collections import defaultdict, deque

class RateLimiter:
    def __init__(self, max_requests: int = 100, window_seconds: int = 60):
        if max_requests <= 0:
            raise ValueError("max_requests must be a positive integer")
        if window_seconds <= 0:
            raise ValueError("window_seconds must be a positive integer")
        
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.lock = threading.Lock()
        # Logs will store timestamps of requests for each key
        self.logs = defaultdict(deque)

    def allow(self, key: str) -> bool:
        current_time = time.time()
        with self.lock:
            self.cleanup_expired_requests(key, current_time)
            if len(self.logs[key]) < self.max_requests:
                self.logs[key].append(current_time)
                return True
            else:
                return False

    def remaining(self, key: str) -> int:
        current_time = time.time()
        with self.lock:
            self.cleanup_expired_requests(key, current_time)
            return self.max_requests - len(self.logs[key])

    def cleanup_expired_requests(self, key: str, current_time: float):
        while self.logs[key] and self.logs[key][0] <= current_time - self.window_seconds:
            self.logs[key].popleft()