import pytest
from src.solution import LRUCache

def test_lru_cache():
    cache = LRUCache(2)
    
    cache.put('a', 1)
    cache.put('b', 2)
    assert cache.get('a') == 1
    
    cache.put('c', 3)
    assert cache.get('b') is None  # 'b' should be evicted
    
    cache.put('d', 4)
    assert cache.get('a') is None  # 'a' should be evicted
    assert cache.get('c') == 3
    assert cache.get('d') == 4

def test_iteration_order():
    cache = LRUCache(2)
    cache.put('x', 10)
    cache.put('y', 20)
    assert list(cache) == [('y', 20), ('x', 10)]
    
    cache.get('x')
    assert list(cache) == [('x', 10), ('y', 20)]
    
    cache.put('z', 30)
    assert list(cache) == [('y', 20), ('z', 30)]

def test_lru_cache_update():
    cache = LRUCache(2)
    cache.put('a', 1)
    cache.put('a', 2)
    assert cache.get('a') == 2

def test_lru_cache_full_capacity():
    cache = LRUCache(2)
    cache.put('a', 1)
    cache.put('b', 2)
    cache.put('c', 3)
    assert cache.get('a') is None
    assert cache.get('b') == 2
    assert cache.get('c') == 3

@pytest.fixture
def large_cache():
    return LRUCache(10000)

def test_large_cache_performance(large_cache):
    for i in range(10000):
        large_cache.put(f'key{i}', i)
    for i in range(10000):
        assert large_cache.get(f'key{i}') == i