import time
import unittest
from rate_limiter import RateLimiter

class TestRateLimiter(unittest.TestCase):

    def test_allow(self):
        limiter = RateLimiter(max_requests=5, window_seconds=1)  # small limits for quick test
        key = "user1"
        
        # Test that initial requests are allowed
        for _ in range(5):
            self.assertTrue(limiter.allow(key))
        
        # Test that further requests are denied
        self.assertFalse(limiter.allow(key))
        
        # Wait for the window to reset
        time.sleep(1)
        self.assertTrue(limiter.allow(key))

    def test_remaining(self):
        limiter = RateLimiter(max_requests=3, window_seconds=1)
        key = "user2"
        
        self.assertEqual(limiter.remaining(key), 3)
        limiter.allow(key)
        self.assertEqual(limiter.remaining(key), 2)
        limiter.allow(key)
        self.assertEqual(limiter.remaining(key), 1)
        limiter.allow(key)
        self.assertEqual(limiter.remaining(key), 0)

        # Check again after window reset
        time.sleep(1)
        self.assertEqual(limiter.remaining(key), 3)

if __name__ == "__main__":
    unittest.main()