import unittest
from src.solution import LRUCache

class TestLRUCache(unittest.TestCase):
    def test_cache_operations(self):
        cache = LRUCache(2)
        
        # Put some values
        cache.put("a", 1)
        cache.put("b", 2)
        
        # Test cache hit
        self.assertEqual(cache.get("a"), 1)
        
        # Cache miss
        self.assertIsNone(cache.get("c"))
        
        # Put over capacity, should evict least recently used "b"
        cache.put("c", 3)
        self.assertIsNone(cache.get("b"))
        self.assertEqual(cache.get("c"), 3)
        
        # Put another, should evict "a"
        cache.put("d", 4)
        self.assertIsNone(cache.get("a"))
        self.assertEqual(cache.get("d"), 4)
        
    def test_iteration_order(self):
        cache = LRUCache(3)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("c", 3)
        
        # Access 'a' so order should change
        cache.get("a")
        
        # Now add new element which should evict 'b'
        cache.put("d", 4)

        # Check if the iteration gives the current LRU order (c -> a -> d)
        self.assertEqual(list(cache), [("c", 3), ("a", 1), ("d", 4)])

if __name__ == "__main__":
    unittest.main()