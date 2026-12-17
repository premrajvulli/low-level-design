[All exercises](../README.md) / 6

# Expense splitting

Split one expense equally in minor currency units.

**Rule** — The sum of shares equals the charge. Participant ordering must not change who gets an extra unit.

## Public interface

```mermaid
classDiagram
class EqualSplit {

}
```

Divide once and distribute the remainder by sorted participant ID. Determinism makes replays easy to compare. Sorting costs O(n log n).

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
result = EqualSplit().allocate(100, ["Z", "A", "B"])
self.assertEqual(result, {"A": 34, "B": 33, "Z": 33})
self.assertEqual(sum(result.values()), 100)
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_expenses -v
```

[Implementation](../solutions/expenses.py) · [Both tests](../tests/test_expenses.py)

## Change the requirement

**Who keeps paying the extra cent?**

Rotate the starting participant with a persisted cursor when fairness across many transactions matters.
