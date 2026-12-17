[All exercises](../README.md) / 7

# Restaurant orders

Track kitchen work and prevent illegal cancellations.

**Rule** — Only an accepted order can start cooking. Once cooking starts, ordinary cancellation is unavailable.

## Public interface

```mermaid
classDiagram
class Order {
  +apply(event)
}
```

Represent legal transitions as a dictionary from current state and event to next state. Lookup takes O(1). A failed lookup leaves the original state unchanged.

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
o = Order()
for action in ("accept", "cook", "finish", "collect"):
    o.apply(action)
self.assertEqual(o.state, "DONE")
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_orders -v
```

[Implementation](../solutions/orders.py) · [Both tests](../tests/test_orders.py)

## Change the requirement

**How would you support a manager override?**

Record a separate authorized compensation event with the operator and reason. Preserve earlier transitions.
