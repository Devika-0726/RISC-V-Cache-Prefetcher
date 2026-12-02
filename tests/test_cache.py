
import unittest

from cache.cache import Cache


class TestCache(unittest.TestCase):

    def setUp(self):
        # Create a cache of 16 bytes with 4-byte blocks
        self.cache = Cache(cache_size=16, block_size=4)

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
        # Blocks 0 and 4 map to the same cache line
        self.cache.access(0)
        result = self.cache.access(16)

        self.assertEqual(result["result"], "MISS")

        # Block 0 was replaced by block 4
        result = self.cache.access(0)

        self.assertEqual(result["result"], "MISS")

    def test_negative_address(self):
        with self.assertRaises(ValueError):
            self.cache.access(-4)

    def test_invalid_address(self):
        with self.assertRaises(TypeError):
            self.cache.access("hello")


if __name__ == "__main__":
    unittest.main()
