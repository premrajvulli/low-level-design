import unittest

from solutions.batcher import Batcher


class TestBatcher(unittest.TestCase):
    def test_example(self):
        self.assertEqual(
            Batcher(5).pack([("a", 3), ("b", 2), ("c", 1)]), [["a", "b"], ["c"]]
        )

    def test_boundary(self):
        self.assertEqual(Batcher(5).pack([]), [])
        with self.assertRaises(ValueError):
            Batcher(5).pack([("large", 6)])
