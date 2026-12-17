"""Split one expense equally in minor currency units.

The sum of shares equals the charge. Participant ordering must not change who gets an extra unit.
"""


class EqualSplit:
    def allocate(self, cents, members):
        ids = sorted(members)
        if not ids or type(cents) is not int or cents < 0 or len(ids) != len(set(ids)):
            raise ValueError("Invalid split")
        base, extra = divmod(cents, len(ids))
        return {name: base + int(i < extra) for i, name in enumerate(ids)}
