import pytest
import threading
from src.solution import LRUCache

@pytest.fixture
def setup_cache():
    return LRUCache(max_capacity=2)

def test_put_and_get(setup_cache):
    cache = setup_cache
    cache.put("1", "one")
    assert cache.get("1") == "one"
    assert cache.get("2") is None

def test_capacity(setup_cache):
    cache = setup_cache
    cache.put("1", "one")
    cache.put("2", "two")
    cache.put("3", "three")
    assert cache.get("1") is None
    assert cache.get("2") == "two"

def test_lru_eviction(setup_cache):
    cache = setup_cache
    cache.put("1", "one")
    cache.put("2", "two")
    cache.get("1")
    cache.put("3", "three")
    assert cache.get("2") is None
    assert cache.get("1") == "one"
    assert cache.get("3") == "three"

def test_iteration(setup_cache):
    cache = setup_cache
    cache.put("1", "one")
    cache.put("2", "two")
    cache.get("1")
    order = list(cache)
    # Update expectation based on LRU cache order: most recently used should come first
    assert order == [("1", "one"), ("2", "two")]

def test_thread_safety():
    cache = LRUCache(max_capacity=2)
    
    def put_values(data):
        for key, value in data:
            cache.put(key, value)

    data1 = [("1", "one"), ("2", "two"), ("3", "three")]
    data2 = [("4", "four"), ("5", "five"), ("6", "six")]

    t1 = threading.Thread(target=put_values, args=(data1,))
    t2 = threading.Thread(target=put_values, args=(data2,))

    t1.start()
    t2.start()
    t1.join()
    t2.join()

    assert cache.get("3") in ["three", None]
    assert cache.get("6") in ["six", None]