class Node:
    """Node for doubly linked list"""
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    """
    LRU Cache implementation using HashMap + Doubly Linked List
    - Most recently used items at the HEAD
    - Least recently used items at the TAIL
    """
    
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}  # key -> Node mapping
        
        # Dummy head and tail for easier operations
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
        
        # Statistics
        self.hits = 0
        self.misses = 0
    
    def _remove(self, node):
        """Remove node from linked list"""
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node
    
    def _add_to_head(self, node):
        """Add node right after head (most recent position)"""
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
    
    def get(self, key):
        """
        Get value from cache. If found, move to head (most recent).
        Returns -1 if not found.
        """
        if key in self.cache:
            self.hits += 1
            node = self.cache[key]
            # Move to head (mark as recently used)
            self._remove(node)
            self._add_to_head(node)
            return node.value
        else:
            self.misses += 1
            return -1
    
    def put(self, key, value):
        """
        Put key-value pair in cache.
        If key exists, update value and move to head.
        If cache is full, remove LRU item (from tail).
        """
        if key in self.cache:
            # Update existing key
            node = self.cache[key]
            node.value = value
            self._remove(node)
            self._add_to_head(node)
        else:
            # Add new key
            new_node = Node(key, value)
            self.cache[key] = new_node
            self._add_to_head(new_node)
            
            # Check capacity
            if len(self.cache) > self.capacity:
                # Remove LRU (node before tail)
                lru_node = self.tail.prev
                self._remove(lru_node)
                del self.cache[lru_node.key]
    
    def get_hit_rate(self):
        """Calculate cache hit rate"""
        total = self.hits + self.misses
        return (self.hits / total * 100) if total > 0 else 0
    
    def display(self):
        """Display current cache state (for debugging)"""
        items = []
        current = self.head.next
        while current != self.tail:
            items.append(f"{current.key}:{current.value}")
            current = current.next
        return " -> ".join(items) if items else "Empty"


# Quick test
if __name__ == "__main__":
    cache = LRUCache(3)
    
    # Test operations
    cache.put(1, "A")
    cache.put(2, "B")
    cache.put(3, "C")
    print(f"After adding 1,2,3: {cache.display()}")
    
    cache.get(1)  # Access 1 (moves to head)
    print(f"After accessing 1: {cache.display()}")
    
    cache.put(4, "D")  # Should evict 2 (LRU)
    print(f"After adding 4: {cache.display()}")
    
    print(f"\nCache Hit Rate: {cache.get_hit_rate():.2f}%")