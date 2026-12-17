"""Retain recently accessed items under a fixed entry limit.

A read refreshes recency. Updating an existing key cannot evict another entry.
"""

from collections import OrderedDict


class Cache:
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("Empty cache")
        self.limit = capacity
        self.rows = OrderedDict()

    def get(self, key):
        value = self.rows[key]
        self.rows.move_to_end(key)
        return value

    def put(self, key, value):
        self.rows[key] = value
        self.rows.move_to_end(key)
        if len(self.rows) > self.limit:
            self.rows.popitem(last=False)
