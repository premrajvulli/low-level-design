"""Suppress repeated signals for the same service and incident kind.

One service must not suppress another. A repeated signal cannot extend the suppression interval.
"""


class Alerts:
    def __init__(self, window):
        if window <= 0:
            raise ValueError("Invalid window")
        self.window = window
        self.sent = {}

    def notify(self, service, kind, now):
        key = (service, kind)
        last = self.sent.get(key)
        if last is not None and now - last < self.window:
            return False
        self.sent[key] = now
        return True
