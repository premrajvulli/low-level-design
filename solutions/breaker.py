"""Stop repeated calls to a failing dependency.

Reject calls during cooldown. After it expires permit one outstanding probe.
"""


class Breaker:
    def __init__(self, limit=2, delay=10):
        if limit < 1 or delay <= 0:
            raise ValueError("Invalid configuration")
        self.limit = limit
        self.delay = delay
        self.failures = 0
        self.resume = None
        self.busy = False

    def begin(self, now):
        if self.busy or (self.resume is not None and now < self.resume):
            return False
        self.busy = True
        return True

    def finish(self, now, ok):
        if not self.busy:
            raise ValueError("No request")
        self.busy = False
        self.failures = 0 if ok else self.failures + 1
        self.resume = now + self.delay if self.failures >= self.limit else None
