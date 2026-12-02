
# ==========================================
# CACHE CONFIGURATION
# ==========================================

CACHE_SIZE = 256
BLOCK_SIZE = 16
WORD_SIZE = 4

NUM_LINES = CACHE_SIZE // BLOCK_SIZE

# Cache architectures
CACHE_ARCHITECTURES = {
    "Direct Mapped": 1,
    "2-Way Set Associative": 2,
    "4-Way Set Associative": 4,
    "Fully Associative": NUM_LINES
}

# Replacement policies
REPLACEMENT_POLICIES = [
    "FIFO",
    "LRU",
    "RANDOM"
]

# Default configuration
CACHE_MAPPING = "Direct Mapped"
DEFAULT_REPLACEMENT_POLICY = "FIFO"
