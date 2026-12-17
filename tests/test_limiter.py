import unittest

from solutions.limiter import Bucket


class TestBucket(unittest.TestCase):
    def test_example(self):
        b = Bucket(2, 1)
        self.assertEqual([b.take(t) for t in (0, 0, 0, 1)], [True, True, False, True])

    def test_boundary(self):
        b = Bucket(1, 1)
        self.assertTrue(b.take(100))
        self.assertFalse(b.take(100))
        with self.assertRaises(ValueError):
            b.take(99)
