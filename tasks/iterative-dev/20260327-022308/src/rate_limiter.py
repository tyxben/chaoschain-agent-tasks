from collections import defaultdict, deque
from threading import Lock
import time

class RateLimiter:
    def __init__(self, max_requests=100, window_seconds=60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = defaultdict(deque)
        self.locks = defaultdict(Lock)
    
    def allow(self, key: str) -> bool:
        current_time = time.time()
        with self.locks[key]:
            queue = self.requests[key]
            # Remove timestamps outside of the current window
            while queue and current_time - queue[0] > self.window_seconds:
                queue.popleft()
            
            if len(queue) < self.max_requests:
                queue.append(current_time)
                return True
            else:
                return False
    
    def remaining(self, key: str) -> int:
        current_time = time.time()
        with self.locks[key]:
            queue = self.requests[key]
            # Remove timestamps outside of the current window
            while queue and current_time - queue[0] > self.window_seconds:
                queue.popleft()
            
            return self.max_requests - len(queue)