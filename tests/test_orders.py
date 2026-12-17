import unittest

from solutions.orders import Order


class TestOrder(unittest.TestCase):
    def test_example(self):
        o = Order()
        for action in ("accept", "cook", "finish", "collect"):
            o.apply(action)
        self.assertEqual(o.state, "DONE")

    def test_boundary(self):
        o = Order()
        o.apply("accept")
        o.apply("cook")
        with self.assertRaises(ValueError):
            o.apply("cancel")
        self.assertEqual(o.state, "COOKING")
