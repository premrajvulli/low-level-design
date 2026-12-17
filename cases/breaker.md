[All exercises](../README.md) / 10

# Circuit breaker

Stop repeated calls to a failing dependency.

**Rule** — Reject calls during cooldown. After it expires permit one outstanding probe.

## Public interface

```mermaid
classDiagram
class Breaker {
  +begin(now)
  +finish(now, ok)
}
```

Track consecutive failures and a probe flag. Use an injected monotonic clock. Each transition is O(1). Only one caller is supported at a time.

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
b = Breaker(1, 10)
b.begin(0)
b.finish(0, False)
self.assertFalse(b.begin(9))
self.assertTrue(b.begin(10))
b.finish(11, True)
self.assertTrue(b.begin(12))
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_breaker -v
```

[Implementation](../solutions/breaker.py) · [Both tests](../tests/test_breaker.py)

## Change the requirement

**What changes for an asynchronous client?**

Use a synchronized permit and generation ID so a late result cannot close a newer circuit.
