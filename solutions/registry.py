"""Promote an evaluated candidate and restore the preceding version.

Reject a failing quality score without changing the active version. Rollback requires history.
"""


class Registry:
    def __init__(self, minimum):
        if not 0 <= minimum <= 1:
            raise ValueError("Invalid threshold")
        self.minimum = minimum
        self.scores = {}
        self.active = None
        self.history = []

    def register(self, version, score):
        if not version or version in self.scores or not 0 <= score <= 1:
            raise ValueError("Invalid release")
        self.scores[version] = score

    def promote(self, version):
        if self.scores[version] < self.minimum:
            raise ValueError("Below quality gate")
        if self.active == version:
            return
        if self.active is not None:
            self.history.append(self.active)
        self.active = version

    def rollback(self):
        if not self.history:
            raise ValueError("No previous version")
        self.active = self.history.pop()
        return self.active
