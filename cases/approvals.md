[All exercises](../README.md) / 12

# Time-bound approval

Allow a different operator to approve a specific deployment.

**Rule** — The requester cannot self-approve and a changed revision invalidates the approval.

## Public interface

```mermaid
classDiagram
class Approval {
  +approve(reviewer, now)
  +consume(revision, now)
}
```

A small state object binds a revision, requester and deadline. Approval and consumption each check expiry in constant time. Identity is supplied by a trusted caller.

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
a = Approval("anna", 2, 20)
a.approve("bob", 10)
a.consume(2, 19)
with self.assertRaises(ValueError):
    a.consume(2, 19)
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_approvals -v
```

[Implementation](../solutions/approvals.py) · [Both tests](../tests/test_approvals.py)

## Change the requirement

**Can the same approval authorize a later release?**

No. Persist the decision against an immutable artifact digest and consume once with an atomic update.
