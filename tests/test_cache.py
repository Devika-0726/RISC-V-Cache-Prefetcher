
import unittest

from cache.cache import Cache


class TestCache(unittest.TestCase):

    def setUp(self):
        self.cache = Cache(
            cache_size=16,
            block_size=4
        )

    # Phase 3 tests

    def test_first_access_is_miss(self):
        result = self.cache.access(0)
        self.assertEqual(result["result"], "MISS")

    def test_repeated_access_is_hit(self):
        self.cache.access(0)
        result = self.cache.access(0)
        self.assertEqual(result["result"], "HIT")

    def test_different_blocks(self):
        addresses = [0, 4, 8, 12]

        for address in addresses:
            result = self.cache.access(address)
            self.assertEqual(result["result"], "MISS")

    def test_cache_statistics(self):
        self.cache.access(0)
        self.cache.access(4)
        self.cache.access(0)

        self.assertEqual(self.cache.hits, 1)
        self.assertEqual(self.cache.misses, 2)

    def test_direct_mapped_conflict(self):
        self.cache.access(0)
        self.cache.access(16)

        result = self.cache.access(0)

        self.assertEqual(result["result"], "MISS")

    def test_negative_address(self):
        with self.assertRaises(ValueError):
            self.cache.access(-4)

    def test_invalid_address(self):
        with self.assertRaises(TypeError):
            self.cache.access("hello")

    # Phase 4 tests

    def test_two_way_associative(self):

        cache = Cache(
            cache_size=16,
            block_size=4,
            associativity=2
        )

        self.assertEqual(cache.num_sets, 2)

        cache.access(0)
        cache.access(8)

        # Both blocks belong to the same set
        result = cache.access(0)

        self.assertEqual(result["result"], "HIT")

    def test_four_way_associative(self):

        cache = Cache(
            cache_size=16,
            block_size=4,
            associativity=4
        )

        self.assertEqual(cache.num_sets, 1)

        for address in [0, 4, 8, 12]:
            cache.access(address)

        result = cache.access(0)

        self.assertEqual(result["result"], "HIT")

    def test_fully_associative(self):

        cache = Cache(
            cache_size=64,
            block_size=4,
            associativity=16
        )

        self.assertEqual(cache.num_sets, 1)
        self.assertEqual(cache.associativity, 16)

        for address in range(0, 64, 4):
            cache.access(address)

        result = cache.access(0)

        self.assertEqual(result["result"], "HIT")

    def test_invalid_associativity(self):

        with self.assertRaises(ValueError):
            Cache(
                cache_size=16,
                block_size=4,
                associativity=3
            )

    def test_cache_eviction(self):

        cache = Cache(
            cache_size=16,
            block_size=4,
            associativity=2
        )

        # Addresses 0, 8 and 16 map to the same set
        cache.access(0)
        cache.access(8)
        cache.access(16)

        self.assertEqual(cache.evictions, 1)

    def test_invalid_cache_configuration(self):

        with self.assertRaises(ValueError):
            Cache(
                cache_size=16,
                block_size=0
            )


if __name__ == "__main__":
    unittest.main()
