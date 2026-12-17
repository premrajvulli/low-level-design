import unittest

from solutions.alerts import Alerts


class TestAlerts(unittest.TestCase):
    def test_example(self):
        a = Alerts(60)
        self.assertEqual(
            [a.notify("api", "down", t) for t in (0, 59, 60)], [True, False, True]
        )

    def test_boundary(self):
        a = Alerts(30)
        self.assertTrue(a.notify("api", "down", 1))
        self.assertTrue(a.notify("db", "down", 1))
        self.assertTrue(a.notify("api", "slow", 1))
