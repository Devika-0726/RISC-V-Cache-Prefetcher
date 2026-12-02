
from cache.cache_line import CacheLine


class Cache:

    def __init__(self, cache_size, block_size):

        # Store cache configuration
        self.cache_size = cache_size
        self.block_size = block_size

        # Calculate number of cache lines
        self.num_lines = cache_size // block_size

        # Create empty cache lines
        self.lines = [
            CacheLine() for _ in range(self.num_lines)
        ]

        # Performance counters
        self.hits = 0
        self.misses = 0

    def get_block_number(self, address):

        # Convert byte address into memory block number
        return address // self.block_size

    def get_cache_index(self, block_number):

        # Find the cache line where the block belongs
        return block_number % self.num_lines

    def get_tag(self, block_number):

        # Calculate tag
        return block_number // self.num_lines

    def access(self, address):

        # Validate memory address
        if not isinstance(address, int) or isinstance(address, bool):
            raise TypeError("Memory address must be an integer")

        if address < 0:
            raise ValueError("Memory address cannot be negative")

        # Step 1: Convert address into block number
        block_number = self.get_block_number(address)

        # Step 2: Find cache index
        index = self.get_cache_index(block_number)

        # Step 3: Calculate tag
        tag = self.get_tag(block_number)

        # Step 4: Get the corresponding cache line
        cache_line = self.lines[index]

        # Step 5: Check whether the block is present
        if cache_line.valid and cache_line.tag == tag:

            self.hits += 1

            result = "HIT"

        else:

            self.misses += 1

            result = "MISS"

            # Load the requested block into cache
            cache_line.load_block(block_number, tag)

        # Return access information
        return {
            "address": address,
            "block_number": block_number,
            "cache_index": index,
            "tag": tag,
            "result": result
        }

    def display_cache(self):

        print("\nCurrent Cache Contents")
        print("----------------------")

        for index, line in enumerate(self.lines):

            print(f"Cache Line {index}: {line.display()}")

    def display_statistics(self):

        total_accesses = self.hits + self.misses

        print("\nCache Statistics")
        print("----------------")

        print(f"Total Accesses : {total_accesses}")
        print(f"Cache Hits     : {self.hits}")
        print(f"Cache Misses   : {self.misses}")

        if total_accesses > 0:

            hit_rate = (self.hits / total_accesses) * 100
            miss_rate = (self.misses / total_accesses) * 100

            print(f"Hit Rate       : {hit_rate:.2f}%")
            print(f"Miss Rate      : {miss_rate:.2f}%")

        else:

            print("Hit Rate       : 0.00%")
            print("Miss Rate      : 0.00%")
