[All exercises](../README.md) / 14

# Alert grouping

Suppress repeated signals for the same service and incident kind.

**Rule** — One service must not suppress another. A repeated signal cannot extend the suppression interval.

## Public interface

```mermaid
classDiagram
class Alerts {
  +notify(service, kind, now)
}
```

Track the last notification time by tuple. Accept a monotonic time input. Checks are O(1) average and storage grows with distinct keys.

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
a = Alerts(60)
self.assertEqual([a.notify("api", "down", t) for t in (0, 59, 60)], [True, False, True])
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_alerts -v
```

[Implementation](../solutions/alerts.py) · [Both tests](../tests/test_alerts.py)

## Change the requirement

**What happens with unbounded label values?**

Normalize service and kind, exclude request IDs and remove expired entries using a time index.
