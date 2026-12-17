# Low-level design in Python

Fifteen small design exercises. Each starts with a rule that has to hold even when a caller retries, changes the order or supplies a boundary value. The examples run in memory under a single caller unless stated otherwise. They isolate one decision, without persistence or production concurrency guarantees.

Start with [room booking](cases/calendar.md), then compare [approval expiry](cases/approvals.md) with [model rollback](cases/registry.md).

| # | Exercise | Rule | Implementation |
| --- | --- | --- | --- |
| 1 | [Parking garage](cases/parking.md) | A plate cannot occupy two bays. Prefer a compact space for a small car. | [Code](solutions/parking.py) · [Tests](tests/test_parking.py) |
| 2 | [Undo and redo](cases/editor.md) | A fresh edit invalidates redo. Retain only the most recent N snapshots. | [Code](solutions/editor.py) · [Tests](tests/test_editor.py) |
| 3 | [LRU cache](cases/cache.md) | A read refreshes recency. Updating an existing key cannot evict another entry. | [Code](solutions/cache.py) · [Tests](tests/test_cache.py) |
| 4 | [Token bucket](cases/limiter.md) | Refilling cannot exceed capacity. A decreasing clock must never grant more tokens. | [Code](solutions/limiter.py) · [Tests](tests/test_limiter.py) |
| 5 | [Room booking](cases/calendar.md) | Adjacent intervals are allowed. Two overlapping intervals cannot coexist. | [Code](solutions/calendar.py) · [Tests](tests/test_calendar.py) |
| 6 | [Expense splitting](cases/expenses.md) | The sum of shares equals the charge. Participant ordering must not change who gets an extra unit. | [Code](solutions/expenses.py) · [Tests](tests/test_expenses.py) |
| 7 | [Restaurant orders](cases/orders.md) | Only an accepted order can start cooking. Once cooking starts, ordinary cancellation is unavailable. | [Code](solutions/orders.py) · [Tests](tests/test_orders.py) |
| 8 | [Transfer ledger](cases/wallet.md) | Balances cannot become negative. Reusing a key with new details must fail. | [Code](solutions/wallet.py) · [Tests](tests/test_wallet.py) |
| 9 | [Priority job queue](cases/scheduler.md) | Equal priorities are FIFO, even for payloads that cannot be compared. | [Code](solutions/scheduler.py) · [Tests](tests/test_scheduler.py) |
| 10 | [Circuit breaker](cases/breaker.md) | Reject calls during cooldown. After it expires permit one outstanding probe. | [Code](solutions/breaker.py) · [Tests](tests/test_breaker.py) |
| 11 | [Weighted traffic routing](cases/router.md) | The same entity and rollout salt must choose the same version across process restarts. | [Code](solutions/router.py) · [Tests](tests/test_router.py) |
| 12 | [Time-bound approval](cases/approvals.md) | The requester cannot self-approve and a changed revision invalidates the approval. | [Code](solutions/approvals.py) · [Tests](tests/test_approvals.py) |
| 13 | [Inference batching](cases/batcher.md) | Never submit an oversized prompt. Every valid item appears exactly once in arrival order. | [Code](solutions/batcher.py) · [Tests](tests/test_batcher.py) |
| 14 | [Alert grouping](cases/alerts.md) | One service must not suppress another. A repeated signal cannot extend the suppression interval. | [Code](solutions/alerts.py) · [Tests](tests/test_alerts.py) |
| 15 | [Model registry](cases/registry.md) | Reject a failing quality score without changing the active version. Rollback requires history. | [Code](solutions/registry.py) · [Tests](tests/test_registry.py) |

## Run

Use Python 3.10+ from this directory. No packages required.

```bash
python3 -m unittest discover -v
python3 -m unittest tests.test_wallet -v
```

## How to practise

First sketch the public methods and list invalid transitions. Next write a failing test and implement only the behavior you need. Ask how the design changes with a second caller, a large data set or a process restart.

The parking, editor and order exercises draw on topics in [a candidate's Microsoft interview account](https://leetcode.com/discuss/post/7620569/) and [a restaurant ordering interview account](https://leetcode.com/discuss/post/8561224/kotak-sde-2-interview-experience-bar-rai-awsp/). These are independent exercises with simplified scope.
