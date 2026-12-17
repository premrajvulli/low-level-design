import unittest

from solutions.calendar import Room


class TestRoom(unittest.TestCase):
    def test_example(self):
        room = Room()
        room.reserve("a", 1, 3)
        room.reserve("b", 3, 4)
        self.assertEqual(room.cancel("b"), (3, 4))

    def test_boundary(self):
        room = Room()
        room.reserve("a", 5, 8)
        with self.assertRaises(ValueError):
            room.reserve("b", 3, 9)
        with self.assertRaises(ValueError):
            room.reserve("b", 4, 4)
