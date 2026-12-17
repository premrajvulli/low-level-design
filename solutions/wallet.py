"""Move money between accounts safely under a repeated request.

Balances cannot become negative. Reusing a key with new details must fail.
"""


class Ledger:
    def __init__(self, balances):
        if any(type(v) is not int or v < 0 for v in balances.values()):
            raise ValueError("Bad balance")
        self.balances = dict(balances)
        self.receipts = {}

    def send(self, key, source, target, amount):
        if not key or source == target or type(amount) is not int or amount <= 0:
            raise ValueError("Invalid transfer")
        request = (source, target, amount)
        if key in self.receipts:
            old, result = self.receipts[key]
            if old != request:
                raise ValueError("Key conflict")
            return result
        available = self.balances[source]
        destination = self.balances[target]
        if amount > available:
            raise ValueError("Insufficient funds")
        self.balances[source] = available - amount
        self.balances[target] = destination + amount
        self.receipts[key] = (request, available - amount)
        return available - amount
