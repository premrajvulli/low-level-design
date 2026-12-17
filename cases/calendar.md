[All exercises](../README.md) / 5

# Room booking

Reserve a room for a time interval and cancel by ID.

**Rule** — Adjacent intervals are allowed. Two overlapping intervals cannot coexist.

## Public interface

```mermaid
classDiagram
class Room {
  +reserve(ref, start, stop)
  +cancel(ref)
}
```

Represent each interval as [start, stop). Overlap requires both starts to precede the other end. A linear scan is O(n) and keeps cancellation by ID simple.

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
room = Room()
room.reserve("a", 1, 3)
room.reserve("b", 3, 4)
self.assertEqual(room.cancel("b"), (3, 4))
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_calendar -v
```

[Implementation](../solutions/calendar.py) · [Both tests](../tests/test_calendar.py)

## Change the requirement

**When would you change the data structure?**

A sorted interval index supports neighbor checks. A database exclusion constraint handles parallel processes.
