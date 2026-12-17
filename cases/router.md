[All exercises](../README.md) / 11

# Weighted traffic routing

Release a model to a stable percentage of entities.

**Rule** — The same entity and rollout salt must choose the same version across process restarts.

## Public interface

```mermaid
classDiagram
class Rollout {
  +version(entity, percent)
}
```

Use a stable hash instead of Python’s randomized string hash. Bucket assignment costs O(length of key). A larger threshold includes the earlier cohort.

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
r = Rollout("r1")
self.assertEqual(r.version("alice", 0), "stable")
self.assertEqual(r.version("alice", 100), "new")
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_router -v
```

[Implementation](../solutions/router.py) · [Both tests](../tests/test_router.py)

## Change the requirement

**Why might 5% of accounts consume half the capacity?**

Heavy users skew traffic. Track request and cost shares in addition to the entity share.
