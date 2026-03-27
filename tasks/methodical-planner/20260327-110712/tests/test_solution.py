import pytest
from threading import Thread
from solution import LRUCache

def test_initialization():
    # Test default capacity
    cache = LRUCache()
    assert cache.max_capacity == 128
    assert len(cache.cache) == 0

    # Test custom capacity
    cache = LRUCache(max_capacity=10)
    assert cache.max_capacity == 10

def test_put_and_get():
    cache = LRUCache(max_capacity=2)

    # Test put and get with normal operation
    cache.put('a', 1)
    assert cache.get('a') == 1

    # Test updating existing key
    cache.put('a', 2)
    assert cache.get('a') == 2

    # Test evicting least recently used item
    cache.put('b', 3)
    cache.put('c', 4)
    # 'a' should be evicted
    assert cache.get('a') is None
    assert cache.get('b') == 3
    assert cache.get('c') == 4

def test_non_existent_key():
    cache = LRUCache()
    assert cache.get('non_existent') is None

def test_string_keys_enforcement():
    cache = LRUCache()
    with pytest.raises(TypeError):
        cache.put(123, 'non-string key')

def test_cache_iteration():
    cache = LRUCache(max_capacity=3)
    cache.put('a', 1)
    cache.put('b', 2)
    cache.put('c', 3)
    # Access 'a' so it becomes the most recently used
    cache.get('a')
    # Now the order should be 'b', 'c', 'a'
    keys = [key for key in cache]
    assert keys == ['b', 'c', 'a']

def test_thread_safety():
    def add_items(cache):
        for i in range(100):
            cache.put(str(i), i)

    cache = LRUCache(max_capacity=100)

    thread1 = Thread(target=add_items, args=(cache,))
    thread2 = Thread(target=add_items, args=(cache,))

    thread1.start()
    thread2.start()

    thread1.join()
    thread2.join()

    # Ensure cache does not exceed max capacity
    assert len(cache.cache) == cache.max_capacity

    # Validate that keys are indeed strings
    for key in cache.cache.keys():
        assert isinstance(key, str)

def test_put_handles_eviction_correctly():
    cache = LRUCache(max_capacity=3)
    cache.put('one', 1)
    cache.put('two', 2)
    cache.put('three', 3)
    # Access 'one' so next 'four' insertion should evict 'two'
    cache.get('one')
    cache.put('four', 4)
    assert cache.get('two') is None
    assert cache.get('one') == 1
    assert cache.get('three') == 3
    assert cache.get('four') == 4