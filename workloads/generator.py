
import random


def sequential_access(
    num_accesses,
    word_size=4,
    start_address=0
):
    """Generate consecutive word-sized memory accesses."""

    return [
        start_address + i * word_size
        for i in range(num_accesses)
    ]


def random_access(
    num_accesses,
    memory_size=4096,
    word_size=4,
    seed=42
):
    """Generate reproducible random, word-aligned addresses."""

    if num_accesses < 0:
        raise ValueError("Number of accesses cannot be negative")

    if memory_size <= 0 or word_size <= 0:
        raise ValueError("Memory size and word size must be positive")

    if memory_size < word_size:
        raise ValueError("Memory size must be at least one word")

    rng = random.Random(seed)
    num_words = memory_size // word_size

    return [
        rng.randrange(num_words) * word_size
        for _ in range(num_accesses)
    ]


def repeated_access(
    num_accesses,
    block_size=16,
    working_set_size=4
):
    """Repeatedly access a small set of cache blocks."""

    if num_accesses < 0 or working_set_size <= 0:
        raise ValueError("Invalid access count or working set size")

    working_set = [
        i * block_size
        for i in range(working_set_size)
    ]

    return [
        working_set[i % working_set_size]
        for i in range(num_accesses)
    ]


def strided_access(
    num_accesses,
    block_size=16,
    stride_blocks=4,
    memory_size=4096
):
    """Access memory at a fixed interval between cache blocks."""

    if num_accesses < 0:
        raise ValueError("Number of accesses cannot be negative")

    if block_size <= 0 or stride_blocks <= 0:
        raise ValueError("Block size and stride must be positive")

    if memory_size < block_size:
        raise ValueError("Memory size must be at least one block")

    num_blocks = memory_size // block_size

    return [
        ((i * stride_blocks) % num_blocks) * block_size
        for i in range(num_accesses)
    ]


def conflict_heavy_access(
    num_accesses,
    cache_size=256,
    block_size=16,
    associativity=4
):
    """Generate blocks mapping to the same cache set."""

    if num_accesses < 0:
        raise ValueError("Number of accesses cannot be negative")

    if cache_size <= 0 or block_size <= 0:
        raise ValueError("Cache size and block size must be positive")

    if cache_size % block_size != 0:
        raise ValueError("Cache size must be divisible by block size")

    num_lines = cache_size // block_size

    if associativity <= 0 or num_lines % associativity != 0:
        raise ValueError("Invalid associativity")

    num_sets = num_lines // associativity

    # These addresses map to the same cache set.
    stride = num_sets * block_size

    conflicting_blocks = [
        i * stride
        for i in range(associativity + 1)
    ]

    return [
        conflicting_blocks[i % len(conflicting_blocks)]
        for i in range(num_accesses)
    ]


def generate_workloads(
    num_accesses=100,
    cache_size=256,
    block_size=16,
    word_size=4
):
    """Generate all five memory workload types."""

    return {
        "Sequential": sequential_access(
            num_accesses,
            word_size
        ),

        "Random": random_access(
            num_accesses,
            memory_size=cache_size * 16,
            word_size=word_size
        ),

        "Repeated": repeated_access(
            num_accesses,
            block_size,
            working_set_size=4
        ),

        "Strided": strided_access(
            num_accesses,
            block_size,
            stride_blocks=4,
            memory_size=cache_size * 16
        ),

        "Conflict-Heavy": conflict_heavy_access(
            num_accesses,
            cache_size,
            block_size,
            associativity=4
        )
    }
