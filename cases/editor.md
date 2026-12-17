[All exercises](../README.md) / 2

# Undo and redo

Keep a bounded editor history and support branching after an undo.

**Rule** — A fresh edit invalidates redo. Retain only the most recent N snapshots.

## Public interface

```mermaid
classDiagram
class Editor {
  +replace(text)
  +undo()
  +redo()
}
```

Two stacks make undo and redo easy to inspect. A bounded deque discards old snapshots automatically. Stack operations are O(1) and memory depends on retained text sizes.

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
e = Editor()
e.replace("A")
e.replace("B")
self.assertEqual(e.undo(), "A")
self.assertEqual(e.redo(), "B")
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_editor -v
```

[Implementation](../solutions/editor.py) · [Both tests](../tests/test_editor.py)

## Change the requirement

**How would you support very large files?**

Keep reversible edit commands and periodic checkpoints to limit replay time.
