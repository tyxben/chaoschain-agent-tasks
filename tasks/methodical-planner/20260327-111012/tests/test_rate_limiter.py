import pytest
import time
import threading
from src.rate_limiter import RateLimiter

def test_initialization_defaults():
    limiter = RateLimiter()
    assert limiter._max_requests == 100
    assert limiter._window_seconds == 60

def test_initialization_custom_values():
    limiter = RateLimiter(max_requests=50, window_seconds=30)
    assert limiter._max_requests == 50
    assert limiter._window_seconds == 30

def test_allow_initial_request():
    limiter = RateLimiter(max_requests=3, window_seconds=10)
    assert limiter.allow('user1') is True

def test_deny_when_exceeding_limit():
    limiter = RateLimiter(max_requests=2, window_seconds=10)
    assert limiter.allow('user1') is True
    assert limiter.allow('user1') is True
    assert limiter.allow('user1') is False

def test_allow_after_window_expiry():
    limiter = RateLimiter(max_requests=2, window_seconds=2)
    assert limiter.allow('user1') is True
    assert limiter.allow('user1') is True
    time.sleep(3)
    assert limiter.allow('user1') is True

def test_remaining_initial_request():
    limiter = RateLimiter(max_requests=3, window_seconds=10)
    limiter.allow('user1')
    assert limiter.remaining('user1') == 2

def test_remaining_after_multiple_requests():
    limiter = RateLimiter(max_requests=3, window_seconds=10)
    limiter.allow('user1')
    limiter.allow('user1')
    assert limiter.remaining('user1') == 1

def test_remaining_after_window_expiry():
    limiter = RateLimiter(max_requests=2, window_seconds=2)
    limiter.allow('user1')
    time.sleep(3)
    assert limiter.remaining('user1') == 2

def test_thread_safety():
    limiter = RateLimiter(max_requests=10, window_seconds=5)
    
    def make_requests(key, num_requests):
        for _ in range(num_requests):
            limiter.allow(key)
    
    thread1 = threading.Thread(target=make_requests, args=('user1', 6))
    thread2 = threading.Thread(target=make_requests, args=('user1', 6))
    
    thread1.start()
    thread2.start()
    
    thread1.join()
    thread2.join()
    
    assert limiter.remaining('user1') == 0

@pytest.mark.parametrize("key", [None, 123, [], {}, object()])
def test_allow_invalid_key(key):
    limiter = RateLimiter()
    with pytest.raises(TypeError):
        limiter.allow(key)

@pytest.mark.parametrize("key", [None, 123, [], {}, object()])
def test_remaining_invalid_key(key):
    limiter = RateLimiter()
    with pytest.raises(TypeError):
        limiter.remaining(key)