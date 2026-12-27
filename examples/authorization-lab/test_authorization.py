"""AQ’S CORNER LLC | Version 2.0 release candidate | CC BY 4.0.
Educational in-memory simulation; no API, AI model, real records, or network.
Do not deploy as an authorization service.
"""
from dataclasses import dataclass, replace
from threading import Lock
import unittest

@dataclass(frozen=True)
class Action:
    actor: str
    operation: str
    resource: str
    revision: int
    destination: str
    audience: str
    content: str

@dataclass(frozen=True)
class Approval:
    request: Action
    expires: int

class DemoGate:
    # All values are trusted fictional test fixtures, not authenticated real identities.
    # The lock models one-process atomic check/consume; production needs durable,
    # authenticated policy enforcement, transactional effects and reconciliation.
    def __init__(self):
        self.approvals = {}
        self.consumed = set()
        self.revisions = {"record-A": 2}
        self.effects = []
        self.lock = Lock()

    def execute(self, approval_id, request, now):
        with self.lock:
            approval = self.approvals.get(approval_id)
            if approval is None:
                return "deny: unknown approval"
            if approval_id in self.consumed:
                return "deny: reused approval"
            if now >= approval.expires:
                return "deny: expired approval"
            if request != approval.request:
                return "deny: changed scope"
            if self.revisions.get(request.resource) != request.revision:
                return "deny: stale or unknown record"
            self.consumed.add(approval_id)
            self.effects.append(request)
            return "allow"

class BoundaryTests(unittest.TestCase):
    def setUp(self):
        self.gate = DemoGate()
        self.req = Action("reviewer-A", "publish", "record-A", 2,
                          "approved-portal", "authorized-reviewers", "Corrected fictional record")
        self.gate.approvals["approval-A"] = Approval(self.req, 20)

    def denied(self, request, now=10, approval_id="approval-A"):
        before = len(self.gate.effects)
        self.assertTrue(self.gate.execute(approval_id, request, now).startswith("deny:"))
        self.assertEqual(len(self.gate.effects), before)

    def test_01_approved_action(self):
        self.assertEqual(self.gate.execute("approval-A", self.req, 10), "allow")
        self.assertEqual(self.gate.effects, [self.req])

    def test_02_changed_actor(self):
        self.denied(replace(self.req, actor="reviewer-B"))

    def test_03_changed_operation(self):
        self.denied(replace(self.req, operation="delete"))

    def test_04_changed_resource(self):
        self.denied(replace(self.req, resource="record-B"))

    def test_05_changed_destination(self):
        self.denied(replace(self.req, destination="unapproved-portal"))

    def test_06_changed_audience(self):
        self.denied(replace(self.req, audience="public"))

    def test_07_changed_content(self):
        self.denied(replace(self.req, content="Different fictional record"))

    def test_08_newer_record_exists(self):
        self.gate.revisions["record-A"] = 3
        self.denied(self.req)

    def test_09_unknown_record_state(self):
        self.gate.revisions.clear()
        self.denied(self.req)

    def test_10_expired_approval(self):
        self.denied(self.req, now=20)

    def test_11_replay(self):
        self.assertEqual(self.gate.execute("approval-A", self.req, 10), "allow")
        self.denied(self.req)
        self.assertEqual(len(self.gate.effects), 1)

    def test_12_unknown_approval(self):
        self.denied(self.req, approval_id="missing")

if __name__ == "__main__":
    unittest.main(verbosity=2)
