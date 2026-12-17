import unittest

from solutions.router import Rollout


class TestRollout(unittest.TestCase):
    def test_example(self):
        r = Rollout("r1")
        self.assertEqual(r.version("alice", 0), "stable")
        self.assertEqual(r.version("alice", 100), "new")

    def test_boundary(self):
        r = Rollout("r1")
        for entity in map(str, range(100)):
            if r.version(entity, 10) == "new":
                self.assertEqual(Rollout("r1").version(entity, 20), "new")
        with self.assertRaises(ValueError):
            r.version("a", 101)
