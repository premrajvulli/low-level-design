import unittest

from solutions.cache import Cache


class TestCache(unittest.TestCase):
    def test_example(self):
        c = Cache(2)
        c.put("a", 1)
        c.put("b", 2)
        c.get("a")
        c.put("c", 3)
        with self.assertRaises(KeyError):
            c.get("b")

    def test_boundary(self):
        c = Cache(1)
        c.put("a", 1)
        c.put("a", 2)
        self.assertEqual(c.get("a"), 2)
        with self.assertRaises(ValueError):
            Cache(0)
