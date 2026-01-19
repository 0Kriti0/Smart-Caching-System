# Smart Caching System: LRU vs LFU Analysis

This project implements and compares two widely used cache replacement
policies — **Least Recently Used (LRU)** and **Least Frequently Used (LFU)** —
to study their behavior under different access patterns.

The goal of this project is to understand how caching strategies impact
system performance and why different policies are suitable for different
workloads.

---

## Project Objectives

- Implement LRU and LFU cache eviction policies
- Analyze cache behavior under realistic access patterns
- Compare hit rates for different cache sizes
- Understand trade-offs between recency-based and frequency-based caching

---

## Technologies Used

- Python 3
- Core Data Structures:
  - Hash Maps
  - Doubly Linked List
  - Ordered Dictionary
- Matplotlib (for visualization)

---

## Project Structure

smart-cache-system/
│
├── lru_cache.py # LRU cache implementation
├── lfu_cache.py # LFU cache implementation
├── performance_analysis.py # Benchmarking and visualization
├── test_cache.py # Functional test cases
├── requirements.txt
└── README.md

---

## Cache Policies Implemented

### LRU (Least Recently Used)

- Evicts the item that has not been accessed for the longest time
- Implemented using:
  - HashMap for O(1) lookup
  - Doubly Linked List to maintain access order
- Commonly used in operating systems and web caches

### LFU (Least Frequently Used)

- Evicts the item with the lowest access frequency
- In case of frequency tie, Least Recently Used is evicted
- Implemented using:
  - Key–frequency mapping
  - Frequency buckets using OrderedDict
- Useful when access patterns are heavily skewed

---

## Access Patterns Simulated

1. **Uniform Access**
   - All keys have equal probability of being accessed

2. **Skewed Access (80–20 pattern)**
   - Small set of keys receive majority of accesses
   - Common in real-world systems (hot items)

3. **Sequential Access**
   - Keys accessed in increasing order
   - Minimal repetition between accesses

---

## Performance Metrics

The system measures:

- Cache hits
- Cache misses
- Cache hit rate (%)
- Execution time (for comparison purposes)

---

## Observations

- Under **uniform access**, both LRU and LFU show similar performance
- Under **skewed access**, LFU achieves higher hit rates due to frequency awareness
- Under **sequential access**, hit rate remains low because repeated accesses are minimal
- As cache size increases, performance of both policies converges

These results highlight that **no single caching policy is optimal for all workloads**.

---

## Learning Outcomes

Through this project, I gained understanding of:

- Cache eviction strategies
- Time–space trade-offs
- Real-world access pattern behavior
- Algorithm performance evaluation
- System-level thinking beyond application code

---

## Why This Project Matters

Caching is a fundamental optimization technique used in:

- Web servers
- Databases
- Operating systems
- Distributed systems
- E-commerce platforms

Understanding cache behavior helps in designing scalable and efficient systems.

---

## Future Improvements

- Add TTL (Time-To-Live) based eviction
- Implement hybrid caching policies (e.g., ARC)
- Simulate concurrent access patterns
- Extend analysis to memory usage trade-offs

---

**Author:** Kriti 
B.Tech CSE (Data Science)  
4th Semester  
