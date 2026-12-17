"""Reserve a room for a time interval and cancel by ID.

Adjacent intervals are allowed. Two overlapping intervals cannot coexist.
"""


class Room:
    def __init__(self):
        self.slots = {}

    def reserve(self, ref, start, stop):
        if start >= stop or ref in self.slots:
            raise ValueError("Bad reservation")
        for a, b in self.slots.values():
            if a < stop and start < b:
                raise ValueError("Conflict")
        self.slots[ref] = (start, stop)

    def cancel(self, ref):
        return self.slots.pop(ref)
