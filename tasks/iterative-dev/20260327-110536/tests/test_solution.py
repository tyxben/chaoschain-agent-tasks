import unittest
from src.solution import LRUCache

class TestLRUCache(unittest.TestCase):
    def test_get_put(self):
        cache = LRUCache(max_capacity=2)

        # Test putting items and getting them
        cache.put('a', 1)
        cache.put('b', 2)
        self.assertEqual(cache.get('a'), 1)  # should return 1
        self.assertEqual(cache.get('b'), 2)  # should return 2

        # Test Over Capacity
        cache.put('c', 3)
        self.assertIsNone(cache.get('a'))  # 'a' should be evicted
        self.assertEqual(cache.get('b'), 2)
        self.assertEqual(cache.get('c'), 3)

    def test_iteration_order(self):
        cache = LRUCache(max_capacity=2)
        cache.put('a', 'apple')
        cache.put('b', 'banana')

        # Access 'a' to make it recently used
        cache.get('a')

        # Add new element 'c' causes eviction of least recently used 'b'
        cache.put('c', 'cherry')
        
        # Check the order of items
        items = list(cache)
        self.assertEqual(items, [('a', 'apple'), ('c', 'cherry')])

    def test_thread_safety(self):
        import threading
        import time
        
        cache = LRUCache(max_capacity=3)
        
        def worker(n):
            for i in range(n):
                cache.put(i, i)
                time.sleep(0.001)
        
        threads = [threading.Thread(target=worker, args=(10,)) for _ in range(5)]
        
        for thread in threads:
            thread.start()
        
        for thread in threads:
            thread.join()
        
        # Final cache size should be 3 due to LRU eviction, check last 3 possibly remaining keys
        final_keys = list(cache.cache.keys())
        self.assertTrue(set(final_keys).issubset(range(7, 10)))
        self.assertTrue(len(cache.cache) <= cache.max_capacity)

if __name__ == '__main__':
    unittest.main()