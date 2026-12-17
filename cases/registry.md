[All exercises](../README.md) / 15

# Model registry

Promote an evaluated candidate and restore the preceding version.

**Rule** — Reject a failing quality score without changing the active version. Rollback requires history.

## Public interface

```mermaid
classDiagram
class Registry {
  +register(version, score)
  +promote(version)
  +rollback()
}
```

Maintain a map from immutable version to score and a stack of prior active releases. Expected O(1) operations. Only one serving environment is modeled.

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
r = Registry(0.8)
for key in ["v1", "v2"]:
    r.register(key, 0.9)
    r.promote(key)
self.assertEqual(r.rollback(), "v1")
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_registry -v
```

[Implementation](../solutions/registry.py) · [Both tests](../tests/test_registry.py)

## Change the requirement

**Why is an F1 score insufficient for a real promotion?**

Check data compatibility, slice regressions, latency and a canary. Record approval and artifact digest.
