
import random


class ReplacementPolicy:

    VALID_POLICIES = ["FIFO", "LRU", "RANDOM"]

    def __init__(self, num_sets, associativity, policy="FIFO"):

        policy = policy.upper()

        if policy not in self.VALID_POLICIES:
            raise ValueError(
                "Policy must be FIFO, LRU, or RANDOM"
            )

        self.policy = policy
        self.num_sets = num_sets
        self.associativity = associativity

        # Tracks when each block entered a cache set
        self.insertion_time = [
            [0] * associativity
            for _ in range(num_sets)
        ]

        # Tracks the most recent access to each block
        self.last_used = [
            [0] * associativity
            for _ in range(num_sets)
        ]

        self.clock = 0

    def record_access(self, set_index, way):

        self.clock += 1

        if self.policy == "LRU":
            self.last_used[set_index][way] = self.clock

    def record_insertion(self, set_index, way):

        self.clock += 1

        self.insertion_time[set_index][way] = self.clock
        self.last_used[set_index][way] = self.clock

    def choose_victim(self, set_index, cache_set):

        valid_ways = [
            way
            for way, line in enumerate(cache_set)
            if line.valid
        ]

        if not valid_ways:
            raise ValueError("No valid cache lines to replace")

        if self.policy == "FIFO":

            return min(
                valid_ways,
                key=lambda way:
                    self.insertion_time[set_index][way]
            )

        elif self.policy == "LRU":

            return min(
                valid_ways,
                key=lambda way:
                    self.last_used[set_index][way]
            )

        elif self.policy == "RANDOM":

            return random.choice(valid_ways)
