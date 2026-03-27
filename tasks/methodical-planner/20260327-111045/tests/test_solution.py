import threading
import pytest
from src.solution import LRUCache

def test_initialization():
    # Test default capacity
    cache = LRUCache()
    assert cache.capacity == 128

    # Test specific capacity
    cache = LRUCache(capacity=10)
    assert cache.capacity == 10

    # Test invalid capacity (automatically adjusted to minimum viable capacity)
    cache = LRUCache(capacity=0)
    assert cache.capacity == 1

def test_single_put_get():
    cache = LRUCache()

    # Add an item and verify retrieval
    cache.put("key1", "value1")
    assert cache.get("key1") == "value1"

def test_eviction_policy():
    cache = LRUCache(capacity=2)

    # Add items up to capacity
    cache.put("key1", "value1")
    cache.put("key2", "value2")
    assert cache.get("key1") == "value1"

    # Add another item, which should trigger eviction of the least recently used item
    cache.put("key3", "value3")
    assert cache.get("key2") is None  # key2 should have been evicted
    assert cache.get("key1") == "value1"
    assert cache.get("key3") == "value3"

def test_update_usage_order():
    cache = LRUCache(capacity=2)

    cache.put("key1", "value1")
    cache.put("key2", "value2")

    # Access key1 to update its usage order
    assert cache.get("key1") == "value1"

    # Adding new key should evict key2, not key1
    cache.put("key3", "value3")
    assert cache.get("key2") is None
    assert cache.get("key1") == "value1"
    assert cache.get("key3") == "value3"

def test_thread_safety():
    cache = LRUCache(capacity=2)

    def worker():
        for i in range(100):
            cache.put(f"key{i}", f"value{i}")

    # Create multiple threads to test thread safety
    threads = [threading.Thread(target=worker) for _ in range(5)]

    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    # After all threads, cache should only contain the last two entries due to capacity
    assert cache.get("key0") is None
    assert cache.get("key1") is None
    assert cache.get("key98") == "value98"
    assert cache.get("key99") == "value99"

def test_iteration_order():
    cache = LRUCache(capacity=3)

    cache.put("key1", "value1")
    cache.put("key2", "value2")
    cache.put("key3", "value3")

    # Access some keys to change usage order
    cache.get("key1")
    cache.put("key4", "value4")  # Evict key2

    # Confirm order
    keys_in_order = [key for key, _ in cache]
    assert keys_in_order == ["key3", "key1", "key4"]   # LRU order

if __name__ == "__main__":
    pytest.main()