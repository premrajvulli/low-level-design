import unittest

from solutions.registry import Registry


class TestRegistry(unittest.TestCase):
    def test_example(self):
        r = Registry(0.8)
        for key in ["v1", "v2"]:
            r.register(key, 0.9)
            r.promote(key)
        self.assertEqual(r.rollback(), "v1")

    def test_boundary(self):
        r = Registry(0.8)
        r.register("v1", 0.8)
        r.promote("v1")
        r.register("v2", 0.5)
        with self.assertRaises(ValueError):
            r.promote("v2")
        self.assertEqual(r.active, "v1")
