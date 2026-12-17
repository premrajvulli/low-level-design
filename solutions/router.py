"""Release a model to a stable percentage of entities.

The same entity and rollout salt must choose the same version across process restarts.
"""

from hashlib import sha256


class Rollout:
    def __init__(self, salt):
        self.salt = salt

    def version(self, entity, percent):
        if not 0 <= percent <= 100:
            raise ValueError("Invalid percentage")
        digest = sha256((self.salt + "/" + entity).encode()).digest()
        bucket = int.from_bytes(digest[:8], "big") % 10000
        return "new" if bucket < percent * 100 else "stable"
