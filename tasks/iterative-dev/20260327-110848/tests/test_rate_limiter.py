import unittest
import time
from rate_limiter import RateLimiter

class TestRateLimiter(unittest.TestCase):
    def setUp(self):
        self.limiter = RateLimiter(max_requests=5, window_seconds=1)

    def test_allow_request(self):
        # Initially allow max_requests
        for _ in range(5):
            self.assertTrue(self.limiter.allow('test'))
        # The next request should not be allowed
        self.assertFalse(self.limiter.allow('test'))

    def test_remaining_requests(self):
        # Allow max_requests initially
        for _ in range(3):
            self.limiter.allow('test')
        # Check remaining requests
        self.assertEqual(self.limiter.remaining('test'), 2)
        self.limiter.allow('test')
        self.assertEqual(self.limiter.remaining('test'), 1)

    def test_request_after_window_expires(self):
        self.limiter.allow('test')
        time.sleep(1.1)  # sleep longer than window_seconds
        self.assertTrue(self.limiter.allow('test'))  # Should be allowed after window expiry
        self.assertEqual(self.limiter.remaining('test'), 4)

    def test_concurrent_access(self):
        import threading
        results = []

        def make_requests():
            for _ in range(5):
                results.append(self.limiter.allow('test'))

        threads = [threading.Thread(target=make_requests) for _ in range(3)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        # We expect not more than max_requests requests to be allowed
        self.assertTrue(sum(results) <= 5)

if __name__ == '__main__':
    unittest.main()