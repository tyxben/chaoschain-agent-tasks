import pytest
from src.solution import RateLimiter
import time
import threading

def test_rate_limiter_allow():
    rl = RateLimiter(max_requests=5, window_seconds=1)
    
    # 5 requests should be allowed
    for _ in range(5):
        assert rl.allow("user1") == True
    
    # 6th request should not be allowed within the same window
    assert rl.allow("user1") == False

def test_rate_limiter_remaining():
    rl = RateLimiter(max_requests=5, window_seconds=1)
    
    # Initially, 5 requests should be allowed, so remaining should be 5
    assert rl.remaining("user2") == 5
    
    # Make 3 requests
    for _ in range(3):
        rl.allow("user2")
    
    # 2 remaining requests should be allowed
    assert rl.remaining("user2") == 2

def test_rate_limiter_window_expiry():
    rl = RateLimiter(max_requests=2, window_seconds=1)
    
    # Allow 2 requests at the start
    rl.allow("user3")
    rl.allow("user3")
    
    # 3rd request not allowed right now
    assert rl.allow("user3") == False
    
    # After waiting for the window to expire, we should be able to make requests again
    time.sleep(1.1)
    
    # Now the request should be allowed again
    assert rl.allow("user3") == True

def test_rate_limiter_thread_safety():
    rl = RateLimiter(max_requests=100, window_seconds=1)
    key = "thread_safe_user"
    results = []

    def make_requests():
        for _ in range(50):
            if rl.allow(key):
                results.append(True)
            else:
                results.append(False)

    threads = [threading.Thread(target=make_requests) for _ in range(2)]

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    # Expect exactly 100 successful true results (50 requests per thread, and max_requests=100)
    assert sum(results) == 100
    assert rl.remaining(key) == 0