"""Allocate a compatible bay and clear it on exit.

A plate cannot occupy two bays. Prefer a compact space for a small car.
"""


class Garage:
    def __init__(self, capacities):
        self.bays = dict(capacities)
        self.parked = {}

    def park(self, plate, size):
        if not plate or size <= 0 or plate in self.parked:
            raise ValueError("Invalid arrival")
        occupied = set(self.parked.values())
        free = [
            (capacity, bay)
            for bay, capacity in self.bays.items()
            if capacity >= size and bay not in occupied
        ]
        if not free:
            raise ValueError("Full")
        self.parked[plate] = min(free)[1]
        return self.parked[plate]

    def leave(self, plate):
        return self.parked.pop(plate)
