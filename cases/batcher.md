[All exercises](../README.md) / 13

# Inference batching

Group prompts under a token ceiling without reordering them.

**Rule** — Never submit an oversized prompt. Every valid item appears exactly once in arrival order.

## Public interface

```mermaid
classDiagram
class Batcher {
  +pack(requests)
}
```

Greedy packing creates the next batch when the next item no longer fits. This single pass is O(n). The initial design stores all completed batches.

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
self.assertEqual(Batcher(5).pack([("a", 3), ("b", 2), ("c", 1)]), [["a", "b"], ["c"]])
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_batcher -v
```

[Implementation](../solutions/batcher.py) · [Both tests](../tests/test_batcher.py)

## Change the requirement

**Why not sort by length first?**

It can reduce padding, but it reorders work. Use an age limit and per-tenant fairness before optimizing throughput.
