"""Run urgent jobs first and preserve arrival order for ties.

Equal priorities are FIFO, even for payloads that cannot be compared.
"""

import heapq
from itertools import count


class Scheduler:
    def __init__(self):
        self.queue = []
        self.sequence = count()

    def submit(self, priority, job):
        if type(priority) is not int:
            raise ValueError("Integer priority required")
        heapq.heappush(self.queue, (priority, next(self.sequence), job))

    def take(self):
        return heapq.heappop(self.queue)[2]
