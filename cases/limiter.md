[All exercises](../README.md) / 4

# Token bucket

Throttle one client while allowing short bursts.

**Rule** — Refilling cannot exceed capacity. A decreasing clock must never grant more tokens.

## Public interface

```mermaid
classDiagram
class Bucket {
  +take(now)
}
```

Inject monotonic time for deterministic tests. Refill lazily on each request, using O(1) state and work per bucket.

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
b = Bucket(2, 1)
self.assertEqual([b.take(t) for t in (0, 0, 0, 1)], [True, True, False, True])
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_limiter -v
```

[Implementation](../solutions/limiter.py) · [Both tests](../tests/test_limiter.py)

## Change the requirement

**Can this enforce a fleet-wide cap?**

Independent buckets multiply capacity. Allocate disjoint quotas or use a shared atomic operation.
