
from cache.cache import Cache

from config import (
    CACHE_SIZE,
    BLOCK_SIZE,
    CACHE_ARCHITECTURES,
    REPLACEMENT_POLICIES
)


def run_simulation(
    architecture_name,
    associativity,
    replacement_policy,
    memory_addresses
):

    print("\n" + "=" * 65)
    print(f"ARCHITECTURE       : {architecture_name}")
    print(f"REPLACEMENT POLICY : {replacement_policy}")
    print("=" * 65)

    cache = Cache(
        cache_size=CACHE_SIZE,
        block_size=BLOCK_SIZE,
        associativity=associativity,
        replacement_policy=replacement_policy
    )

    print(f"Cache Size    : {CACHE_SIZE} bytes")
    print(f"Block Size    : {BLOCK_SIZE} bytes")
    print(f"Total Lines   : {cache.num_lines}")
    print(f"Associativity : {associativity}-Way")
    print(f"Number of Sets: {cache.num_sets}")

    print("\nMemory Access Simulation")
    print("-" * 65)

    for address in memory_addresses:

        result = cache.access(address)

        print(
            f"Address: {result['address']:4} | "
            f"Block: {result['block_number']:3} | "
            f"Set: {result['cache_index']:2} | "
            f"Way: {result['way']:2} | "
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

    print("=" * 75)
    print(" RISC-V CONFIGURABLE CACHE SIMULATOR")
    print(" PHASE 5: REPLACEMENT POLICY COMPARISON")
    print("=" * 75)

    # Memory access workload
    memory_addresses = [
        0, 64, 128, 192, 256,
        0, 64, 128, 192, 256,
        0, 64, 128, 192, 256
    ]

    results = {}

    # Compare every architecture with every policy
    for architecture_name, associativity in CACHE_ARCHITECTURES.items():

        for policy in REPLACEMENT_POLICIES:

            key = f"{architecture_name} - {policy}"

            statistics = run_simulation(
                architecture_name,
                associativity,
                policy,
                memory_addresses
            )

            results[key] = statistics

    # Final comparison table
    print("\n" + "=" * 95)
    print(" FINAL CACHE AND REPLACEMENT POLICY COMPARISON")
    print("=" * 95)

    print(
        f"{'Configuration':<40}"
        f"{'Hits':<8}"
        f"{'Misses':<9}"
        f"{'Evictions':<11}"
        f"{'Hit Rate':<12}"
        f"{'Miss Rate':<12}"
    )

    print("-" * 95)

    for name, stats in results.items():

        print(
            f"{name:<40}"
            f"{stats['hits']:<8}"
            f"{stats['misses']:<9}"
            f"{stats['evictions']:<11}"
            f"{stats['hit_rate']:<12.2f}"
            f"{stats['miss_rate']:<12.2f}"
        )


if __name__ == "__main__":
    main()
