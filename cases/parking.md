[All exercises](../README.md) / 1

# Parking garage

Allocate a compatible bay and clear it on exit.

**Rule** — A plate cannot occupy two bays. Prefer a compact space for a small car.

## Public interface

```mermaid
classDiagram
class Garage {
  +park(plate, size)
  +leave(plate)
}
```

Scan the available bays in order. The first compatible choice keeps larger bays free. A small garage can afford O(n) lookup. A larger one needs an ordered free list per size.

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
g = Garage({"A": 2, "B": 1})
self.assertEqual(g.park("car", 1), "B")
self.assertEqual(g.park("van", 2), "A")
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_parking -v
```

[Implementation](../solutions/parking.py) · [Both tests](../tests/test_parking.py)

## Change the requirement

**What if two gates allocate at once?**

Use a unique active ticket per plate and a conditional update on the bay in one transaction.
