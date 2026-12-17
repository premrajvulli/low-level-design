import unittest

from solutions.scheduler import Scheduler


class TestScheduler(unittest.TestCase):
    def test_example(self):
        s = Scheduler()
        s.submit(5, "regular")
        s.submit(1, "urgent")
        self.assertEqual(s.take(), "urgent")

    def test_boundary(self):
        s = Scheduler()
        s.submit(1, {"id": 1})
        s.submit(1, {"id": 2})
        self.assertEqual([s.take()["id"], s.take()["id"]], [1, 2])
        with self.assertRaises(IndexError):
            s.take()
