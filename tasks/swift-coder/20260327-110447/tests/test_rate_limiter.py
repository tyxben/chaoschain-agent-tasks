import pytest
from src.rate_limiter import RateLimiter
import time
import threading

def test_rate_limiter_allows_initial_requests():
    rate_limiter = RateLimiter(max_requests=5, window_seconds=1)
    key = "user_123"

    for _ in range(5):
        assert rate_limiter.allow(key) is True
    assert rate_limiter.allow(key) is False

def test_rate_limiter_remaining():
    rate_limiter = RateLimiter(max_requests=5, window_seconds=1)
    key = "user_123"

    for _ in range(3):
        rate_limiter.allow(key)
    
    assert rate_limiter.remaining(key) == 2

def test_rate_limiter_expiry():
    rate_limiter = RateLimiter(max_requests=3, window_seconds=1)
    key = "user_123"

    for _ in range(3):
        rate_limiter.allow(key)
    
    time.sleep(1.1)
    assert rate_limiter.allow(key) is True

def test_concurrent_access():
    rate_limiter = RateLimiter(max_requests=10, window_seconds=2)
    key = "user_123"
    allow_results = []

    def make_requests():
        for _ in range(5):
            result = rate_limiter.allow(key)
            if result:
                allow_results.append(result)

    thread1 = threading.Thread(target=make_requests)
    thread2 = threading.Thread(target=make_requests)

    thread1.start()
    thread2.start()

    thread1.join()
    thread2.join()

    assert len(allow_results) == 10

if __name__ == "__main__":
    pytest.main()