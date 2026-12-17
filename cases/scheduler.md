[All exercises](../README.md) / 9

# Priority job queue

Run urgent jobs first and preserve arrival order for ties.

**Rule** — Equal priorities are FIFO, even for payloads that cannot be compared.

## Public interface

```mermaid
classDiagram
class Scheduler {
  +submit(priority, job)
  +take()
}
```

A heap stores priority, sequence and job. A strictly increasing sequence prevents the heap from comparing arbitrary payloads. Insert and remove are O(log n).

## Work through the example

From the first unit test, with `self` supplied by `unittest.TestCase`.

```python
s = Scheduler()
s.submit(5, "regular")
s.submit(1, "urgent")
self.assertEqual(s.take(), "urgent")
```

Predict what the second test will do. Check the state before and after the boundary condition.

```bash
python3 -m unittest tests.test_scheduler -v
```

[Implementation](../solutions/scheduler.py) · [Both tests](../tests/test_scheduler.py)

## Change the requirement

**Can an ordinary job starve?**

Yes. Add weighted queues or promote aging jobs at fixed intervals.
