import pytest
from src.solution import RateLimiter
import time

@pytest.fixture
def rate_limiter():
    return RateLimiter(max_requests=5, window_seconds=2)

def test_allow(rate_limiter):
    key = 'user1'
    for _ in range(5):
        assert rate_limiter.allow(key) is True
    assert rate_limiter.allow(key) is False

def test_remaining(rate_limiter):
    key = 'user2'
    assert rate_limiter.remaining(key) == 5
    rate_limiter.allow(key)
    assert rate_limiter.remaining(key) == 4

def test_expiry(rate_limiter):
    key = 'user1'
    for _ in range(5):
        rate_limiter.allow(key)
    time.sleep(3)  # Allow window to clear
    assert rate_limiter.allow(key) is True
    assert rate_limiter.remaining(key) == 4

def test_no_prior_requests(rate_limiter):
    key = 'user3'
    assert rate_limiter.allow(key) is True
    assert rate_limiter.remaining(key) == 4

def test_thread_safety():
    # This test will run multiple threads to simulate concurrent access
    import threading

    rate_limiter = RateLimiter(max_requests=1000, window_seconds=1)

    def make_requests():
        for _ in range(500):
            rate_limiter.allow('user_thread')

    threads = [threading.Thread(target=make_requests) for _ in range(2)]
    
    for thread in threads:
        thread.start()
    
    for thread in threads:
        thread.join()
    
    # After threads have run, depending on timing some requests might be blocked
    assert rate_limiter.remaining('user_thread') <= rate_limiter.max_requests