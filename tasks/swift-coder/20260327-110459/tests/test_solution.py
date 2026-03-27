import pytest
from src.solution import LRUCache

def test_get_put():
    cache = LRUCache(max_capacity=2)
    cache.put("1", 1)
    cache.put("2", 2)
    assert cache.get("1") == 1
    cache.put("3", 3)  # LRU key "2" should be evicted
    assert cache.get("2") is None
    cache.put("4", 4)  # LRU key "1" should be evicted
    assert cache.get("1") is None
    assert cache.get("3") == 3
    assert cache.get("4") == 4

def test_iteration_order():
    cache = LRUCache(max_capacity=3)
    cache.put("1", 1)
    cache.put("2", 2)
    cache.put("3", 3)
    # First cache full scan: "1", "2", "3"
    cache.get("1")  # "1" becomes MRU
    cache.put("4", 4)  # "2" should be evicted
    items = list(cache)
    assert items == [("3", 3), ("1", 1), ("4", 4)]

def test_thread_safety():
    # This test is a placeholder. Real thread-safety tests
    # should involve multi-threading scenarios testing.
    cache = LRUCache(max_capacity=2)
    cache.put("1", 1)
    assert cache.get("1") == 1

# Run tests
pytest.main(["-v"])