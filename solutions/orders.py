"""Track kitchen work and prevent illegal cancellations.

Only an accepted order can start cooking. Once cooking starts, ordinary cancellation is unavailable.
"""

from typing import ClassVar


class Order:
    transitions: ClassVar = {
        ("NEW", "accept"): "ACCEPTED",
        ("NEW", "cancel"): "CANCELLED",
        ("ACCEPTED", "cook"): "COOKING",
        ("ACCEPTED", "cancel"): "CANCELLED",
        ("COOKING", "finish"): "READY",
        ("READY", "collect"): "DONE",
    }

    def __init__(self):
        self.state = "NEW"

    def apply(self, event):
        key = (self.state, event)
        if key not in self.transitions:
            raise ValueError("Illegal transition")
        self.state = self.transitions[key]
        return self.state
