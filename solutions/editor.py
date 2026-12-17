"""Keep a bounded editor history and support branching after an undo.

A fresh edit invalidates redo. Retain only the most recent N snapshots.
"""

from collections import deque


class Editor:
    def __init__(self, limit=10):
        if limit < 1:
            raise ValueError("Positive limit required")
        self.text = ""
        self.past = deque(maxlen=limit)
        self.future = []

    def replace(self, text):
        self.past.append(self.text)
        self.text = text
        self.future.clear()

    def undo(self):
        if self.past:
            self.future.append(self.text)
            self.text = self.past.pop()
        return self.text

    def redo(self):
        if self.future:
            self.past.append(self.text)
            self.text = self.future.pop()
        return self.text
