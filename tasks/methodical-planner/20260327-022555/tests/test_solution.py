import pytest
import threading
import time
from src.solution import RateLimiter

def test_initial_request_allowed():
    """Test that the first request for a new key is allowed."""
    limiter = RateLimiter()
    assert limiter.allow("user1"), "First request should be allowed."

def test_requests_exceeding_limit():
    """Test that requests beyond the limit are not allowed."""
    limiter = RateLimiter(max_requests=3, window_seconds=60)
    for _ in range(3):
        assert limiter.allow("user2"), "Should allow up to limit requests."
    assert not limiter.allow("user2"), "Should not allow more than limit requests."

def test_remaining_requests():
    """Test that the remaining requests are correctly reported."""
    limiter = RateLimiter(max_requests=5, window_seconds=60)
    limiter.allow("user3")
    assert limiter.remaining("user3") == 4, "Remaining requests should be correctly calculated."

def test_window_expiry():
    """Test that the window expiry resets the allowance."""
    limiter = RateLimiter(max_requests=2, window_seconds=1)  # Short window for testing
    assert limiter.allow("user4"), "First request should be allowed."
    assert limiter.allow("user4"), "Second request should be allowed."
    time.sleep(1.5)  # Wait for the window to expire
    assert limiter.allow("user4"), "Requests should be allowed after window expiry."

def test_no_requests_for_new_key():
    """Test that no requests have been recorded for a new key."""
    limiter = RateLimiter()
    assert limiter.remaining("new_user") == 100, "All requests should be remaining for a new key."

def test_concurrent_access():
    """Test concurrent access to ensure thread safety."""
    limiter = RateLimiter(max_requests=100, window_seconds=10)

    def make_requests():
        for _ in range(50):
            limiter.allow("concurrent_user")

    threads = [threading.Thread(target=make_requests) for _ in range(3)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    # Adjusted expectation to allow max reduction, not expecting negative remaining
    expected_remaining = max(0, 100 - 150) 
    assert limiter.remaining("concurrent_user") == expected_remaining, "Concurrent requests should be tracked correctly."

def test_allow_first_request_for_new_key():
    """Test that the allow method initializes state for a new key and allows the first request."""
    limiter = RateLimiter(max_requests=1, window_seconds=60)
    assert limiter.allow("user5"), "The first request should always be allowed for a new key."

def test_edge_case_zero_max_requests():
    """Test how the limiter handles a zero max_requests (should not allow any requests)."""
    limiter = RateLimiter(max_requests=0, window_seconds=60)
    assert not limiter.allow("user6"), "When max_requests is zero, no requests should be allowed."

def test_edge_case_zero_window():
    """Test allowable requests when window_seconds is set to zero (should functionally act like an infinite window)."""
    limiter = RateLimiter(max_requests=5, window_seconds=0)
    for _ in range(5):
        assert limiter.allow("user7"), "Any requests up to the limit should be allowed."
    assert not limiter.allow("user7"), "Exceeded limit requests should not be allowed."