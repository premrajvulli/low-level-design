"""Throttle one client while allowing short bursts.

Refilling cannot exceed capacity. A decreasing clock must never grant more tokens.
"""

from math import isfinite


class Bucket:
    def __init__(self, capacity, rate):
        if not (isfinite(capacity) and isfinite(rate) and capacity >= 1 and rate > 0):
            raise ValueError("Invalid budget")
        self.limit = self.tokens = capacity
        self.rate = rate
        self.last = 0

    def take(self, now):
        if not isfinite(now) or now < self.last:
            raise ValueError("Invalid clock")
        self.tokens = min(self.limit, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if self.tokens < 1:
            return False
        self.tokens -= 1
        return True
