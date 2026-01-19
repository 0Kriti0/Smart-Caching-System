from lru_cache import LRUCache
from lfu_cache import LFUCache

def test_lru():
    print("Testing LRU Cache...")
    cache = LRUCache(3)
    
    cache.put(1, "A")
    cache.put(2, "B")
    cache.put(3, "C")
    assert cache.get(1) == "A"
    
    cache.put(4, "D")  # Should evict 2
    assert cache.get(2) == -1  # 2 was evicted
    assert cache.get(1) == "A"  # 1 still exists
    
    print("✓ LRU tests passed!")

def test_lfu():
    print("Testing LFU Cache...")
    cache = LFUCache(2)
    
    cache.put(1, "A")
    cache.put(2, "B")
    cache.get(1)  # 1 now has freq=2
    
    cache.put(3, "C")  # Should evict 2 (freq=1)
    assert cache.get(2) == -1  # 2 was evicted
    assert cache.get(1) == "A"  # 1 still exists
    
    print("✓ LFU tests passed!")

if __name__ == "__main__":
    test_lru()
    test_lfu()
    print("\n✓ All tests passed!")