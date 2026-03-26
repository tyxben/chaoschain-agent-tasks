import pytest
import time
from src.rate_limiter import RateLimiter

def test_initial_request_is_allowed():
    limiter = RateLimiter()
    assert limiter.allow("user1") is True
    assert limiter.remaining("user1") == 99

def test_exceed_request_limit():
    limiter = RateLimiter(max_requests=3, window_seconds=60)
    assert limiter.allow("user1") is True
    assert limiter.allow("user1") is True
    assert limiter.allow("user1") is True
    assert limiter.allow("user1") is False
    assert limiter.remaining("user1") == 0

def test_window_expiry_resets_limit():
    limiter = RateLimiter(max_requests=1, window_seconds=1)
    assert limiter.allow("user1") is True
    assert limiter.allow("user1") is False
    time.sleep(1.1)  # Sleep to ensure the window has expired
    assert limiter.allow("user1") is True

def test_remaining_requests():
    limiter = RateLimiter(max_requests=5, window_seconds=60)
    assert limiter.allow("user2") is True
    assert limiter.remaining("user2") == 4
    limiter.allow("user2")
    assert limiter.remaining("user2") == 3

def test_thread_safety_under_concurrent_access():
    limiter = RateLimiter(max_requests=10, window_seconds=60)

    def simulate_requests(key):
        for _ in range(5):
            limiter.allow(key)

    from threading import Thread

    thread1 = Thread(target=simulate_requests, args=("concurrent_user",))
    thread2 = Thread(target=simulate_requests, args=("concurrent_user",))
    thread1.start()
    thread2.start()
    thread1.join()
    thread2.join()

    assert limiter.remaining("concurrent_user") == max(0, 10 - 10)