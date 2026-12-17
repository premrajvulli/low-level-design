"""Group prompts under a token ceiling without reordering them.

Never submit an oversized prompt. Every valid item appears exactly once in arrival order.
"""


class Batcher:
    def __init__(self, budget):
        if type(budget) is not int or budget < 1:
            raise ValueError("Bad limit")
        self.budget = budget

    def pack(self, requests):
        batches = []
        current = []
        total = 0
        for key, size in requests:
            if type(size) is not int or not 0 < size <= self.budget:
                raise ValueError("Bad token count")
            if total + size > self.budget:
                batches.append(current)
                current = []
                total = 0
            current.append(key)
            total += size
        if current:
            batches.append(current)
        return batches
