import unittest

from solutions.parking import Garage


class TestGarage(unittest.TestCase):
    def test_example(self):
        g = Garage({"A": 2, "B": 1})
        self.assertEqual(g.park("car", 1), "B")
        self.assertEqual(g.park("van", 2), "A")

    def test_boundary(self):
        g = Garage({"A": 1})
        g.park("car", 1)
        with self.assertRaises(ValueError):
            g.park("car", 1)
        self.assertEqual(g.leave("car"), "A")
        self.assertEqual(g.park("other", 1), "A")
