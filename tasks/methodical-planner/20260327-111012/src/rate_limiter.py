import time
import threading

class RateLimiter:
    def __init__(self, max_requests: int = 100, window_seconds: int = 60):
        self._max_requests = max_requests
        self._window_seconds = window_seconds
        self._request_logs = {}
        self._locks = {}

    def allow(self, key: str) -> bool:
        if not isinstance(key, str):
            raise TypeError("Key must be a string")
        
        with self._get_lock(key):
            self._initialize_key(key)
            self._cleanup_expired_requests(key)
            
            if len(self._request_logs[key]) < self._max_requests:
                self._request_logs[key].append(time.time())
                return True
            else:
                return False

    def remaining(self, key: str) -> int:
        if not isinstance(key, str):
            raise TypeError("Key must be a string")

        with self._get_lock(key):
            self._initialize_key(key)
            self._cleanup_expired_requests(key)
            return self._max_requests - len(self._request_logs[key])

    def _cleanup_expired_requests(self, key: str):
        current_time = time.time()
        self._request_logs[key] = [
            timestamp for timestamp in self._request_logs[key]
            if current_time - timestamp < self._window_seconds
        ]

    def _initialize_key(self, key: str):
        if key not in self._request_logs:
            self._request_logs[key] = []
            self._locks[key] = threading.Lock()

    def _get_lock(self, key: str) -> threading.Lock:
        # Create the lock lazily to avoid unnecessary lock creation
        if key not in self._locks:
            with threading.Lock():
                if key not in self._locks:  # Check again to ensure thread safety
                    self._locks[key] = threading.Lock()
        return self._locks[key]