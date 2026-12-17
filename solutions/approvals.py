"""Allow a different operator to approve a specific deployment.

The requester cannot self-approve and a changed revision invalidates the approval.
"""


class Approval:
    def __init__(self, owner, revision, deadline):
        self.owner = owner
        self.revision = revision
        self.deadline = deadline
        self.state = "pending"

    def approve(self, reviewer, now):
        if (
            not reviewer
            or reviewer == self.owner
            or now >= self.deadline
            or self.state != "pending"
        ):
            raise ValueError("Review denied")
        self.state = "approved"

    def consume(self, revision, now):
        if (
            self.state != "approved"
            or revision != self.revision
            or now >= self.deadline
        ):
            raise ValueError("Invalid grant")
        self.state = "used"
