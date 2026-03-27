import pytest
from src.solution import LRUCache
import threading

def test_lru_cache_initialization():
    cache = LRUCache()
    assert cache.capacity == 128

    cache = LRUCache(10)
    assert cache.capacity == 10

    with pytest.raises(ValueError):
        LRUCache(0)
    with pytest.raises(ValueError):
        LRUCache(-1)

def test_lru_cache_put_and_get():
    cache = LRUCache(2)
    
    cache.put("a", 1)
    assert cache.get("a") == 1
    
    cache.put("b", 2)
    assert cache.get("b") == 2
    
    cache.put("c", 3)
    assert cache.get("a") is None
    assert cache.get("b") == 2
    assert cache.get("c") == 3

def test_lru_cache_update_existing_key():
    cache = LRUCache(2)
    
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 3)

    assert cache.get("a") == 3
    assert cache.get("b") == 2

def test_lru_cache_eviction_order():
    cache = LRUCache(3)
    
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("c", 3)
    cache.get("a")  # Access "a"
    cache.put("d", 4)

    assert cache.get("a") == 1
    assert cache.get("b") is None
    assert cache.get("c") == 3
    assert cache.get("d") == 4

def test_lru_cache_iteration_order():
    cache = LRUCache(3)
    
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("c", 3)
    cache.get("a")
    cache.put("d", 4)

    expected_order = [("d", 4), ("a", 1), ("c", 3)]
    assert list(cache) == expected_order

def test_lru_cache_concurrent_access():
    cache = LRUCache(2)

    def worker_put():
        for _ in range(100):
            cache.put("a", 1)
            cache.put("b", 2)

    def worker_get():
        for _ in range(100):
            cache.get("a")
            cache.get("b")

    threads = []
    for _ in range(4):  
        t_put = threading.Thread(target=worker_put)
        t_get = threading.Thread(target=worker_get)
        threads.append(t_put)
        threads.append(t_get)
        t_put.start()
        t_get.start()

    for t in threads:
        t.join()

    assert cache.get("a") in [1, None]
    assert cache.get("b") in [2, None]