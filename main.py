
from cache.cache import Cache

from config import (
    CACHE_SIZE,
    BLOCK_SIZE,
    WORD_SIZE,
    CACHE_ARCHITECTURES,
    REPLACEMENT_POLICIES
)

from workloads.generator import generate_workloads
from evaluation.plots import generate_all_plots


def run_simulation(
    architecture_name,
    associativity,
    replacement_policy,
    memory_addresses
):
    """Run one cache simulation and return its statistics."""

    cache = Cache(
        cache_size=CACHE_SIZE,
        block_size=BLOCK_SIZE,
        associativity=associativity,
        replacement_policy=replacement_policy
    )

    for address in memory_addresses:
        cache.access(address)

    return cache.get_statistics()


def main():

    print("=" * 110)
    print(" RISC-V CONFIGURABLE CACHE SIMULATOR")
    print(" PHASE 6: MEMORY WORKLOAD PERFORMANCE EVALUATION")
    print("=" * 110)

    # Display cache configuration
    print("\nCACHE CONFIGURATION")
    print("-" * 50)
    print(f"Cache Size          : {CACHE_SIZE} bytes")
    print(f"Cache Block Size    : {BLOCK_SIZE} bytes")
    print(f"Word Size           : {WORD_SIZE} bytes")
    print(f"Number of Cache Lines: {CACHE_SIZE // BLOCK_SIZE}")
    print(f"Cache Architectures : {len(CACHE_ARCHITECTURES)}")
    print(f"Replacement Policies: {len(REPLACEMENT_POLICIES)}")

    # Generate all five workloads
    workloads = generate_workloads(
        num_accesses=100,
        cache_size=CACHE_SIZE,
        block_size=BLOCK_SIZE,
        word_size=WORD_SIZE
    )

    results = {}

    # Evaluate every workload with every architecture and policy
    for workload_name, memory_addresses in workloads.items():

        print("\n" + "=" * 75)
        print(f"EVALUATING WORKLOAD: {workload_name}")
        print("=" * 75)

        print(f"Total Memory Accesses: {len(memory_addresses)}")
        print(f"First 10 Addresses   : {memory_addresses[:10]}")

        for architecture_name, associativity in CACHE_ARCHITECTURES.items():

            for policy in REPLACEMENT_POLICIES:

                statistics = run_simulation(
                    architecture_name,
                    associativity,
                    policy,
                    memory_addresses
                )

                key = (
                    workload_name,
                    architecture_name,
                    policy
                )

                results[key] = statistics

    # Display final comparison table
    print("\n" + "=" * 110)
    print(" FINAL WORKLOAD PERFORMANCE COMPARISON")
    print("=" * 110)

    print(
        f"{'Workload':<18}"
        f"{'Architecture':<27}"
        f"{'Policy':<10}"
        f"{'Hits':<8}"
        f"{'Misses':<9}"
        f"{'Evictions':<11}"
        f"{'Hit Rate':<12}"
        f"{'Miss Rate':<12}"
    )

    print("-" * 110)

    for (workload, architecture, policy), stats in results.items():

        print(
            f"{workload:<18}"
            f"{architecture:<27}"
            f"{policy:<10}"
            f"{stats['hits']:<8}"
            f"{stats['misses']:<9}"
            f"{stats['evictions']:<11}"
            f"{stats['hit_rate']:<12.2f}"
            f"{stats['miss_rate']:<12.2f}"
        )

    print("-" * 110)

    print(f"Total Workloads       : {len(workloads)}")
    print(f"Total Architectures   : {len(CACHE_ARCHITECTURES)}")
    print(f"Total Replacement Policies: {len(REPLACEMENT_POLICIES)}")
    print(f"Total Simulations     : {len(results)}")
        # PHASE 7: Generate performance visualization graphs
    generate_all_plots(results)
    print("\nPHASE 6 EVALUATION COMPLETED")


if __name__ == "__main__":
    main()
