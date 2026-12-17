[All exercises](../README.md) / 3

# LRU cache

Retain recently accessed items under a fixed entry limit.

**Rule** — A read refreshes recency. Updating an existing key cannot evict another entry.

## Public interface

```mermaid
classDiagram
class Cache {
  +get(key)
  +put(key, value)
}
```

An ordered dictionary combines lookup with an eviction list. Move hits to the tail and remove from the head. Expected O(1) access.

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
c = Cache(2)
c.put("a", 1)
c.put("b", 2)
c.get("a")
c.put("c", 3)
with self.assertRaises(KeyError):
    c.get("b")
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_cache -v
```

[Implementation](../solutions/cache.py) · [Both tests](../tests/test_cache.py)

## Change the requirement

**What changes for a byte budget?**

Track sizes and evict multiple entries until the new value fits. Specify behavior for oversized values.
