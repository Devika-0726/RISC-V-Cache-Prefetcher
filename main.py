
from cache.cache import Cache

from config import (
    CACHE_SIZE,
    BLOCK_SIZE,
    CACHE_ARCHITECTURES
)


def run_simulation(name, associativity, memory_addresses):

    print("\n" + "=" * 55)
    print(f" CACHE ARCHITECTURE: {name}")
    print("=" * 55)

    cache = Cache(
        cache_size=CACHE_SIZE,
        block_size=BLOCK_SIZE,
        associativity=associativity
    )

    print(f"Cache Size       : {CACHE_SIZE} bytes")
    print(f"Block Size       : {BLOCK_SIZE} bytes")
    print(f"Total Lines      : {cache.num_lines}")
    print(f"Associativity    : {associativity}-Way")
    print(f"Number of Sets   : {cache.num_sets}")

    print("\nMemory Access Simulation")
    print("-" * 55)

    for address in memory_addresses:

        result = cache.access(address)

        print(
            f"Address: {result['address']:4} | "
            f"Block: {result['block_number']:3} | "
            f"Set: {result['cache_index']:2} | "
            f"Way: {result['way']:2} | "
            f"Tag: {result['tag']:3} | "
            f"Result: {result['result']}"
        )

        if result["evicted_block"] is not None:
            print(
                f"       Evicted Block: "
                f"{result['evicted_block']}"
            )

    cache.display_cache()
    cache.display_statistics()

    return cache.get_statistics()


def main():

    print("=" * 55)
    print(" RISC-V CONFIGURABLE CACHE SIMULATOR")
    print(" PHASE 4: CACHE ARCHITECTURE COMPARISON")
    print("=" * 55)

    # Conflict-heavy memory access workload
    memory_addresses = [
        0, 64, 128, 192, 256,
        0, 64, 128, 192, 256,
        0, 64, 128, 192, 256
    ]

    results = {}

    # Run all cache architectures
    for name, associativity in CACHE_ARCHITECTURES.items():

        statistics = run_simulation(
            name,
            associativity,
            memory_addresses
        )

        results[name] = statistics

    # Final comparison
    print("\n" + "=" * 75)
    print(" FINAL CACHE ARCHITECTURE COMPARISON")
    print("=" * 75)

    print(
        f"{'Architecture':<25}"
        f"{'Hits':<10}"
        f"{'Misses':<10}"
        f"{'Evictions':<12}"
        f"{'Hit Rate':<12}"
        f"{'Miss Rate':<12}"
    )

    print("-" * 75)

    for name, stats in results.items():

        print(
            f"{name:<25}"
            f"{stats['hits']:<10}"
            f"{stats['misses']:<10}"
            f"{stats['evictions']:<12}"
            f"{stats['hit_rate']:<12.2f}"
            f"{stats['miss_rate']:<12.2f}"
        )


if __name__ == "__main__":
    main()
