
class CacheLine:

    def __init__(self):
        # Initially, the cache line is empty
        self.valid = False

        # Tag identifies which memory block is stored
        self.tag = None

        # Stores the memory block number
        self.block_number = None

    def load_block(self, block_number, tag):
        # Store a new memory block in this cache line
        self.valid = True
        self.block_number = block_number
        self.tag = tag

    def clear(self):
        # Empty the cache line
        self.valid = False
        self.tag = None
        self.block_number = None

    def display(self):
        if self.valid:
            return f"Block {self.block_number} (Tag: {self.tag})"
        else:
            return "Empty"
