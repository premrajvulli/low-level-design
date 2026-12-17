import unittest

from solutions.editor import Editor


class TestEditor(unittest.TestCase):
    def test_example(self):
        e = Editor()
        e.replace("A")
        e.replace("B")
        self.assertEqual(e.undo(), "A")
        self.assertEqual(e.redo(), "B")

    def test_boundary(self):
        e = Editor(1)
        e.replace("A")
        e.replace("B")
        e.undo()
        self.assertEqual(e.undo(), "A")
        e.replace("C")
        self.assertEqual(e.redo(), "C")
