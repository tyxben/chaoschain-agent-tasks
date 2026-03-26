import unittest
from rate_limiter import RateLimiter
import time

class TestRateLimiter(unittest.TestCase):
    
    def test_allow_request(self):
        limiter = RateLimiter(max_requests=5, window_seconds=1)
        key = "user1"
        for _ in range(5):
            self.assertTrue(limiter.allow(key))
        self.assertFalse(limiter.allow(key))  # Should be false on the sixth request

    def test_remaining_requests(self):
        limiter = RateLimiter(max_requests=5, window_seconds=1)
        key = "user1"
        for _ in range(3):
            limiter.allow(key)
        self.assertEqual(limiter.remaining(key), 2)
    
    def test_window_expiry(self):
        limiter = RateLimiter(max_requests=2, window_seconds=1)
        key = "user1"
        self.assertTrue(limiter.allow(key))
        self.assertTrue(limiter.allow(key))
        self.assertFalse(limiter.allow(key))
        time.sleep(1.1)  # Wait until window expires
        self.assertTrue(limiter.allow(key))  # Should be true again after window expires

if __name__ == "__main__":
    unittest.main()