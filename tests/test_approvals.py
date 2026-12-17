import unittest

from solutions.approvals import Approval


class TestApproval(unittest.TestCase):
    def test_example(self):
        a = Approval("anna", 2, 20)
        a.approve("bob", 10)
        a.consume(2, 19)
        with self.assertRaises(ValueError):
            a.consume(2, 19)

    def test_boundary(self):
        a = Approval("anna", 2, 20)
        with self.assertRaises(ValueError):
            a.approve("anna", 10)
        a.approve("bob", 10)
        with self.assertRaises(ValueError):
            a.consume(3, 11)
        with self.assertRaises(ValueError):
            a.consume(2, 20)
