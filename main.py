
from cache.cache import Cache
from config import CACHE_SIZE, BLOCK_SIZE


def main():

    print("===================================")
    print("   RISC-V BASIC CACHE SIMULATOR")
    print("===================================")

    # Create cache
    cache = Cache(
        cache_size=CACHE_SIZE,
        block_size=BLOCK_SIZE
    )

    # Memory access sequence
    memory_addresses = [0, 4, 8, 12, 0, 4, 16, 20]

    print("\nMemory Access Simulation")
    print("------------------------")

    # Process each memory access
    for address in memory_addresses:

        result = cache.access(address)

        print(
            f"Address: {result['address']:3} | "
            f"Block: {result['block_number']:2} | "
            f"Index: {result['cache_index']:2} | "
            f"Tag: {result['tag']:2} | "
            f"Result: {result['result']}"
        )

        # Display cache after every access
        cache.display_cache()

    # Display final statistics
    cache.display_statistics()


if __name__ == "__main__":
    main()
