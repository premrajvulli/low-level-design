import unittest

from solutions.expenses import EqualSplit


class TestEqualSplit(unittest.TestCase):
    def test_example(self):
        result = EqualSplit().allocate(100, ["Z", "A", "B"])
        self.assertEqual(result, {"A": 34, "B": 33, "Z": 33})
        self.assertEqual(sum(result.values()), 100)

    def test_boundary(self):
        with self.assertRaises(ValueError):
            EqualSplit().allocate(9, ["A", "A"])
        with self.assertRaises(ValueError):
            EqualSplit().allocate(1.5, ["A"])
