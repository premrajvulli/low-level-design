import unittest

from solutions.breaker import Breaker


class TestBreaker(unittest.TestCase):
    def test_example(self):
        b = Breaker(1, 10)
        b.begin(0)
        b.finish(0, False)
        self.assertFalse(b.begin(9))
        self.assertTrue(b.begin(10))
        b.finish(11, True)
        self.assertTrue(b.begin(12))

    def test_boundary(self):
        b = Breaker(1, 1)
        b.begin(0)
        b.finish(0, False)
        self.assertTrue(b.begin(1))
        self.assertFalse(b.begin(1))
        b.finish(1, False)
        self.assertFalse(b.begin(1))
