
# Cache Configuration

CACHE_SIZE = 16       # Total cache size in bytes
BLOCK_SIZE = 4        # Size of each cache block in bytes

# Calculate the number of cache lines
NUM_LINES = CACHE_SIZE // BLOCK_SIZE

# Cache architecture for Phase 3
CACHE_MAPPING = "direct_mapped"
