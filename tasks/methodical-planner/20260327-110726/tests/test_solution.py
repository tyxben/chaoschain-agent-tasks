import pytest
import threading
import time
from src.solution import RateLimiter

@pytest.fixture
def rate_limiter():
    return RateLimiter(max_requests=10, window_seconds=5)

def test_first_request_is_allowed(rate_limiter):
    assert rate_limiter.allow('user1') is True
    assert rate_limiter.remaining('user1') == 9

def test_exceeding_limit_rejects_request(rate_limiter):
    for _ in range(10):
        assert rate_limiter.allow('user1') is True
    assert rate_limiter.allow('user1') is False
    assert rate_limiter.remaining('user1') == 0

def test_allows_request_after_window_expiry(rate_limiter):
    for _ in range(10):
        rate_limiter.allow('user1')
    time.sleep(5)  # wait for the window to expire
    assert rate_limiter.allow('user1') is True
    assert rate_limiter.remaining('user1') == 9

def test_concurrent_requests_handling(rate_limiter):
    def attempt_request():
        return rate_limiter.allow('user2')
    
    # Create threads equal to the max requests
    threads = [threading.Thread(target=attempt_request) for _ in range(10)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    
    # All requests should have been allowed
    assert rate_limiter.remaining('user2') == 0
    assert rate_limiter.allow('user2') is False

def test_malformed_key_raises_value_error(rate_limiter):
    with pytest.raises(ValueError):
        rate_limiter.allow('')

def test_different_keys_independence(rate_limiter):
    for _ in range(5):
        assert rate_limiter.allow('user1') is True
    for i in range(10):
        assert rate_limiter.allow('user2') is True
        assert rate_limiter.remaining('user2') == 9 - i
    assert rate_limiter.remaining('user1') == 5

def test_no_shared_state_across_instances():
    limiter1 = RateLimiter(max_requests=5, window_seconds=3)
    limiter2 = RateLimiter(max_requests=3, window_seconds=3)
    
    for _ in range(5):
        assert limiter1.allow('user3') is True
    for _ in range(3):
        assert limiter2.allow('user3') is True
    
    assert limiter1.allow('user3') is False
    assert limiter2.allow('user3') is False

def test_edge_case_allow_after_expiry_but_other_requests_in_window(rate_limiter):
    rate_limiter.allow('user4')
    time.sleep(4)  # wait for less than the window
    rate_limiter.allow('user4')
    time.sleep(5)  # wait for the remaining window to expire
    assert rate_limiter.allow('user4') is True  # Should be allowed