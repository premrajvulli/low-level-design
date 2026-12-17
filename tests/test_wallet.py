import unittest

from solutions.wallet import Ledger


class TestLedger(unittest.TestCase):
    def test_example(self):
        w = Ledger({"a": 100, "b": 0})
        for _ in range(2):
            self.assertEqual(w.send("x", "a", "b", 60), 40)
        self.assertEqual(w.balances, {"a": 40, "b": 60})

    def test_boundary(self):
        w = Ledger({"a": 5, "b": 0})
        w.send("x", "a", "b", 1)
        with self.assertRaises(ValueError):
            w.send("x", "a", "b", 2)
        with self.assertRaises(ValueError):
            w.send("y", "a", "b", 8)
        self.assertEqual(w.balances["a"], 4)
