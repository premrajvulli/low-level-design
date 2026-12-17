[All exercises](../README.md) / 8

# Transfer ledger

Move money between accounts safely under a repeated request.

**Rule** — Balances cannot become negative. Reusing a key with new details must fail.

## Public interface

```mermaid
classDiagram
class Ledger {
  +send(key, source, target, amount)
}
```

Store the original request and result by key. Validate the entire transfer before changing either account. O(1) average lookup, O(n) receipt storage.

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
w = Ledger({"a": 100, "b": 0})
for _ in range(2):
    self.assertEqual(w.send("x", "a", "b", 60), 40)
self.assertEqual(w.balances, {"a": 40, "b": 60})
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_wallet -v
```

[Implementation](../solutions/wallet.py) · [Both tests](../tests/test_wallet.py)

## Change the requirement

**How does this survive a process crash?**

Persist the receipt and balanced entries in the same database transaction. Serialize balance updates.
