from collections import defaultdict, OrderedDict


class LFUCache:
    """
    LFU Cache implementation using frequency-based eviction
    - Tracks access frequency for each key
    - Evicts least frequently used item
    - If tie, evicts least recently used among them
    """
    
    def __init__(self, capacity):
        self.capacity = capacity
        self.min_freq = 0
        
        # key -> (value, frequency)
        self.key_value_freq = {}
        
        # frequency -> OrderedDict of keys (maintains insertion order)
        self.freq_keys = defaultdict(OrderedDict)
        
        # Statistics
        self.hits = 0
        self.misses = 0
    
    def _update_freq(self, key):
        """Update frequency of a key after access"""
        value, freq = self.key_value_freq[key]
        
        # Remove from current frequency list
        del self.freq_keys[freq][key]
        
        # If this was the only key at min_freq and it moved up
        if not self.freq_keys[freq] and freq == self.min_freq:
            self.min_freq += 1
        
        # Add to next frequency list
        new_freq = freq + 1
        self.freq_keys[new_freq][key] = None
        self.key_value_freq[key] = (value, new_freq)
    
    def get(self, key):
        """
        Get value from cache. If found, increment its frequency.
        Returns -1 if not found.
        """
        if key not in self.key_value_freq:
            self.misses += 1
            return -1
        
        self.hits += 1
        self._update_freq(key)
        return self.key_value_freq[key][0]
    
    def put(self, key, value):
        """
        Put key-value pair in cache.
        If cache is full, evict least frequently used item.
        """
        if self.capacity <= 0:
            return
        
        if key in self.key_value_freq:
            # Update existing key
            self.key_value_freq[key] = (value, self.key_value_freq[key][1])
            self._update_freq(key)
        else:
            # Check if cache is full
            if len(self.key_value_freq) >= self.capacity:
                # Evict LFU item (first item in min_freq list)
                evict_key, _ = self.freq_keys[self.min_freq].popitem(last=False)
                del self.key_value_freq[evict_key]
            
            # Add new key with frequency 1
            self.key_value_freq[key] = (value, 1)
            self.freq_keys[1][key] = None
            self.min_freq = 1
    
    def get_hit_rate(self):
        """Calculate cache hit rate"""
        total = self.hits + self.misses
        return (self.hits / total * 100) if total > 0 else 0
    
    def display(self):
        """Display current cache state with frequencies"""
        items = []
        for key, (value, freq) in self.key_value_freq.items():
            items.append(f"{key}:{value}(f={freq})")
        return " | ".join(items) if items else "Empty"


# Quick test
if __name__ == "__main__":
    cache = LFUCache(3)
    
    # Test operations
    cache.put(1, "A")
    cache.put(2, "B")
    cache.put(3, "C")
    print(f"After adding 1,2,3: {cache.display()}")
    
    cache.get(1)  # Frequency of 1 increases
    cache.get(1)  # Frequency of 1 increases again
    print(f"After accessing 1 twice: {cache.display()}")
    
    cache.put(4, "D")  # Should evict 2 or 3 (lowest frequency)
    print(f"After adding 4: {cache.display()}")
    
    print(f"\nCache Hit Rate: {cache.get_hit_rate():.2f}%")