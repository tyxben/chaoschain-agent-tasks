import time
import unittest
from src.rate_limiter import RateLimiter

class TestRateLimiter(unittest.TestCase):
    def setUp(self):
        self.rate_limiter = RateLimiter(max_requests=5, window_seconds=2)
        
    def test_allow_initial(self):
        key = "user1"
        self.assertTrue(self.rate_limiter.allow(key))
    
    def test_allow_within_limit(self):
        key = "user1"
        for _ in range(5):
            self.assertTrue(self.rate_limiter.allow(key))
    
    def test_deny_when_exceeded(self):
        key = "user1"
        for _ in range(5):
            self.rate_limiter.allow(key)
        self.assertFalse(self.rate_limiter.allow(key))
    
    def test_remaining_at_start(self):
        key = "user1"
        self.assertEqual(self.rate_limiter.remaining(key), 5)
    
    def test_remaining_after_requests(self):
        key = "user1"
        for _ in range(3):
            self.rate_limiter.allow(key)
        self.assertEqual(self.rate_limiter.remaining(key), 2)
    
    def test_allow_after_window_expiry(self):
        key = "user1"
        for _ in range(5):
            self.rate_limiter.allow(key)
        time.sleep(3)  # Wait for the window to expire
        self.assertTrue(self.rate_limiter.allow(key))

if __name__ == "__main__":
    unittest.main()