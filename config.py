
# ==========================================
# PHASE 4: CACHE CONFIGURATION
# ==========================================

# Total cache capacity in bytes
CACHE_SIZE = 64

# Size of each cache block in bytes
BLOCK_SIZE = 4

# Total number of cache lines
NUM_LINES = CACHE_SIZE // BLOCK_SIZE

# Cache architectures to be evaluated
CACHE_ARCHITECTURES = {
    "Direct Mapped": 1,
    "2-Way Set Associative": 2,
    "4-Way Set Associative": 4,
    "Fully Associative": NUM_LINES
}

# Default architecture
CACHE_MAPPING = "Direct Mapped"
