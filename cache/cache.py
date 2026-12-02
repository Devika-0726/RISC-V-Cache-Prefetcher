
from cache.cache_line import CacheLine


class Cache:

    def __init__(self, cache_size, block_size, associativity=1):

        # Validate configuration FIRST
        if cache_size <= 0 or block_size <= 0:
            raise ValueError(
                "Cache size and block size must be positive"
            )

        if cache_size % block_size != 0:
            raise ValueError(
                "Cache size must be divisible by block size"
            )

        # Cache configuration
        self.cache_size = cache_size
        self.block_size = block_size
        self.num_lines = cache_size // block_size

        if associativity <= 0 or associativity > self.num_lines:
            raise ValueError("Invalid associativity")

        if self.num_lines % associativity != 0:
            raise ValueError(
                "Number of cache lines must be divisible by associativity"
            )

        self.associativity = associativity

        # Calculate number of sets
        self.num_sets = self.num_lines // associativity

        # Create cache sets
        self.sets = [
            [CacheLine() for _ in range(associativity)]
            for _ in range(self.num_sets)
        ]

        # Round-robin replacement pointers
        self.next_victim = [0] * self.num_sets

        # Statistics
        self.hits = 0
        self.misses = 0
        self.evictions = 0

    def get_block_number(self, address):
        return address // self.block_size

    def get_cache_index(self, block_number):
        return block_number % self.num_sets

    def get_tag(self, block_number):
        return block_number // self.num_sets

    def access(self, address):

        if not isinstance(address, int) or isinstance(address, bool):
            raise TypeError("Memory address must be an integer")

        if address < 0:
            raise ValueError("Memory address cannot be negative")

        block_number = self.get_block_number(address)
        index = self.get_cache_index(block_number)
        tag = self.get_tag(block_number)

        cache_set = self.sets[index]

        # Search all ways in the selected set
        for way, line in enumerate(cache_set):

            if line.valid and line.tag == tag:

                self.hits += 1

                return {
                    "address": address,
                    "block_number": block_number,
                    "cache_index": index,
                    "tag": tag,
                    "way": way,
                    "result": "HIT",
                    "evicted_block": None
                }

        # Cache miss
        self.misses += 1

        # Find an empty way
        empty_way = None

        for way, line in enumerate(cache_set):

            if not line.valid:
                empty_way = way
                break

        evicted_block = None

        if empty_way is not None:

            victim_way = empty_way

        else:

            # Round-robin replacement
            victim_way = self.next_victim[index]

            evicted_block = cache_set[victim_way].block_number

            self.evictions += 1

            self.next_victim[index] = (
                self.next_victim[index] + 1
            ) % self.associativity

        # Load requested block
        cache_set[victim_way].load_block(
            block_number, tag
        )

        return {
            "address": address,
            "block_number": block_number,
            "cache_index": index,
            "tag": tag,
            "way": victim_way,
            "result": "MISS",
            "evicted_block": evicted_block
        }

    def display_cache(self):

        print("\nCurrent Cache Contents")
        print("----------------------")

        for set_index, cache_set in enumerate(self.sets):

            print(f"Set {set_index}:")

            for way, line in enumerate(cache_set):

                print(f"  Way {way}: {line.display()}")

    def display_statistics(self):

        total = self.hits + self.misses

        hit_rate = (
            self.hits / total * 100 if total else 0
        )

        miss_rate = (
            self.misses / total * 100 if total else 0
        )

        print("\nCache Statistics")
        print("----------------")

        print(f"Total Accesses : {total}")
        print(f"Cache Hits     : {self.hits}")
        print(f"Cache Misses   : {self.misses}")
        print(f"Evictions      : {self.evictions}")
        print(f"Hit Rate       : {hit_rate:.2f}%")
        print(f"Miss Rate      : {miss_rate:.2f}%")

    def get_statistics(self):

        total = self.hits + self.misses

        return {
            "accesses": total,
            "hits": self.hits,
            "misses": self.misses,
            "evictions": self.evictions,
            "hit_rate": (
                self.hits / total * 100 if total else 0
            ),
            "miss_rate": (
                self.misses / total * 100 if total else 0
            )
        }
