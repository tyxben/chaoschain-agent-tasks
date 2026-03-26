import pytest
from src.solution import RateLimiter
import threading
import time

def test_initialization():
    # Test default initialization
    rate_limiter = RateLimiter()
    assert rate_limiter.max_requests == 100
    assert rate_limiter.window_seconds == 60

    # Test with custom parameters
    rate_limiter = RateLimiter(max_requests=50, window_seconds=30)
    assert rate_limiter.max_requests == 50
    assert rate_limiter.window_seconds == 30

    # Test invalid initialization parameters
    with pytest.raises(ValueError):
        RateLimiter(max_requests=-1, window_seconds=60)
    
    with pytest.raises(ValueError):
        RateLimiter(max_requests=100, window_seconds=-10)

def test_allow_method():
    rate_limiter = RateLimiter(max_requests=2, window_seconds=1)
    key = 'test_key'

    # Initially should allow requests
    assert rate_limiter.allow(key) is True
    assert rate_limiter.allow(key) is True

    # Should not allow more than max_requests
    assert rate_limiter.allow(key) is False

def test_remaining_method():
    rate_limiter = RateLimiter(max_requests=3, window_seconds=1)
    key = 'another_key'

    # Initially, all slots should be available
    assert rate_limiter.remaining(key) == 3
    
    # After one request, two should be remaining
    rate_limiter.allow(key)
    assert rate_limiter.remaining(key) == 2
    
    # Exhaust all slots
    rate_limiter.allow(key)
    rate_limiter.allow(key)
    assert rate_limiter.remaining(key) == 0

def test_window_expiry():
    rate_limiter = RateLimiter(max_requests=1, window_seconds=1)
    key = 'expiry_test_key'

    # Allow the first request
    assert rate_limiter.allow(key) is True

    # No more requests should be allowed
    assert rate_limiter.allow(key) is False

    # Wait for the window to expire
    time.sleep(1.1)
    
    # Should allow request after window expiry
    assert rate_limiter.allow(key) is True

def test_concurrent_requests():
    rate_limiter = RateLimiter(max_requests=10, window_seconds=2)
    key = 'concurrent_key'
    results = []

    def make_requests():
        for _ in range(5):
            results.append(rate_limiter.allow(key))

    # Start two threads to make requests concurrently
    threads = [threading.Thread(target=make_requests) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    # Ensure exactly 10 requests were allowed
    assert results.count(True) == 10
    assert results.count(False) == 0

def test_cleanup_expired_requests():
    rate_limiter = RateLimiter(max_requests=1, window_seconds=1)
    key = 'cleanup_key'

    # Make a request to register the key
    rate_limiter.allow(key)

    # Directly test cleanup by accessing internal state
    # Note: This assumes we have access to protected cleanup method or internal state during testing
    time.sleep(1.1)
    current_time = time.time()
    rate_limiter.cleanup_expired_requests(key, current_time)

    # Now allow method should permit the request
    assert rate_limiter.allow(key) is True