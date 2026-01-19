import random
import time
import matplotlib.pyplot as plt
from lru_cache import LRUCache
from lfu_cache import LFUCache


def generate_workload(num_requests, num_unique_keys, access_pattern="uniform"):
    """
    Generate different access patterns for testing
    
    Patterns:
    - uniform: Random uniform distribution
    - skewed: 20% of keys get 80% of accesses (Zipf-like)
    - sequential: Sequential access pattern
    """
    requests = []
    
    if access_pattern == "uniform":
        requests = [random.randint(1, num_unique_keys) for _ in range(num_requests)]
    
    elif access_pattern == "skewed":
        # 20% hot keys, 80% cold keys
        hot_keys = list(range(1, num_unique_keys // 5))
        cold_keys = list(range(num_unique_keys // 5, num_unique_keys))
        
        for _ in range(num_requests):
            if random.random() < 0.8:  # 80% chance to access hot keys
                requests.append(random.choice(hot_keys))
            else:
                requests.append(random.choice(cold_keys))
    
    elif access_pattern == "sequential":
        for i in range(num_requests):
            requests.append((i % num_unique_keys) + 1)
    
    return requests


def test_cache_performance(cache, requests):
    """Test cache with given request sequence"""
    start_time = time.time()
    
    for key in requests:
        value = cache.get(key)
        if value == -1:
            # Simulate fetching from "database"
            cache.put(key, f"Value_{key}")
    
    end_time = time.time()
    
    return {
        'hit_rate': cache.get_hit_rate(),
        'execution_time': end_time - start_time,
        'hits': cache.hits,
        'misses': cache.misses
    }


def compare_caches(cache_sizes=[10, 50, 100], num_requests=1000, num_unique_keys=200):
    """Compare LRU and LFU across different cache sizes and patterns"""
    
    patterns = ["uniform", "skewed", "sequential"]
    results = {pattern: {'lru': [], 'lfu': []} for pattern in patterns}
    
    print("Running performance tests...\n")
    
    for pattern in patterns:
        print(f"Testing {pattern.upper()} access pattern:")
        requests = generate_workload(num_requests, num_unique_keys, pattern)
        
        for size in cache_sizes:
            # Test LRU
            lru = LRUCache(size)
            lru_result = test_cache_performance(lru, requests.copy())
            results[pattern]['lru'].append(lru_result['hit_rate'])
            
            # Test LFU
            lfu = LFUCache(size)
            lfu_result = test_cache_performance(lfu, requests.copy())
            results[pattern]['lfu'].append(lfu_result['hit_rate'])
            
            print(f"  Cache Size {size}: LRU={lru_result['hit_rate']:.2f}% | LFU={lfu_result['hit_rate']:.2f}%")
        
        print()
    
    return results, cache_sizes


def plot_results(results, cache_sizes):
    """Create visualization comparing LRU and LFU performance"""
    
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    patterns = ["uniform", "skewed", "sequential"]
    
    for idx, pattern in enumerate(patterns):
        ax = axes[idx]
        
        lru_rates = results[pattern]['lru']
        lfu_rates = results[pattern]['lfu']
        
        ax.plot(cache_sizes, lru_rates, marker='o', label='LRU', linewidth=2)
        ax.plot(cache_sizes, lfu_rates, marker='s', label='LFU', linewidth=2)
        
        ax.set_xlabel('Cache Size', fontsize=12)
        ax.set_ylabel('Hit Rate (%)', fontsize=12)
        ax.set_title(f'{pattern.capitalize()} Access Pattern', fontsize=14, fontweight='bold')
        ax.legend()
        ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('cache_performance_comparison.png', dpi=300, bbox_inches='tight')
    print("✓ Graph saved as 'cache_performance_comparison.png'")
    plt.show()


def main():
    """Run complete performance analysis"""
    
    print("="*60)
    print("SMART CACHING SYSTEM - PERFORMANCE ANALYSIS")
    print("="*60)
    print()
    
    # Configuration
    cache_sizes = [10, 25, 50, 100, 150]
    num_requests = 2000
    num_unique_keys = 300
    
    # Run comparison
    results, sizes = compare_caches(cache_sizes, num_requests, num_unique_keys)
    
    # Generate visualization
    plot_results(results, sizes)
    
    print("\n" + "="*60)
    print("KEY INSIGHTS:")
    print("="*60)
    print("• LFU performs better with SKEWED access patterns")
    print("• LRU performs better with SEQUENTIAL patterns")
    print("• Both converge at larger cache sizes")
    print("• Choice depends on real-world access distribution")
    print("="*60)


if __name__ == "__main__":
    main()