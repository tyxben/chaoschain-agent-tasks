import unittest
from src.solution import LRUCache

class TestLRUCache(unittest.TestCase):

    def test_put_and_get(self):
        cache = LRUCache(max_capacity=2)
        cache.put("a", 1)
        cache.put("b", 2)
        self.assertEqual(cache.get("a"), 1)
        self.assertEqual(cache.get("b"), 2)
        self.assertIsNone(cache.get("c"))

    def test_lru_eviction(self):
        cache = LRUCache(max_capacity=2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("c", 3)  # should evict "a"
        self.assertIsNone(cache.get("a"))
        self.assertEqual(cache.get("b"), 2)
        self.assertEqual(cache.get("c"), 3)

    def test_update_existing_key(self):
        cache = LRUCache(max_capacity=2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("a", 3)  # update "a"
        self.assertEqual(cache.get("a"), 3)
        self.assertEqual(cache.get("b"), 2)

    def test_iteration_order(self):
        cache = LRUCache(max_capacity=3)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("c", 3)
        cache.get("a")  # "a" should be most recently used
        expected_order = [("b", 2), ("c", 3), ("a", 1)]  # LRU order from oldest to most recent
        self.assertEqual(list(cache), expected_order)

if __name__ == '__main__':
    unittest.main()