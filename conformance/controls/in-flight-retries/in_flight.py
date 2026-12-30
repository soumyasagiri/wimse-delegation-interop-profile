"""Offline Step 6 examples for one active action. Run with Python 3.

The original dispatch has already happened. Every submission passes
Steps 1-5 with a fresh proof. G and J name grants, not proof identifiers.
R is the current request key, Q is unused, and J is unredeemed. S, H,
A and F denote the subject, holder, action and operation fingerprint.
Only these bindings are in scope. There are no other retained attempts.
"""
import unittest
from typing import NamedTuple


class Binding(NamedTuple):
    sub: str = "S"
    holder: str = "H"
    grant: str = "G"
    request: str = "R"
    action: str = "A"
    fingerprint: str = "F"


class Result(NamedTuple):
    http: int
    reason: str
    reservation: Binding
    new_dispatches: int = 0
    retry_after_required: bool = False


def retry(active, incoming, *, known_active=True):
    """Compare one submission with an existing reservation.

    The only alternative to known active here is unavailable status
    during required reconciliation. Neither branch settles the action.
    """
    if (incoming.sub, incoming.action) != (active.sub, active.action):
        raise ValueError("requires the same action record")
    same_grant = incoming.grant == active.grant
    same_key = incoming.request == active.request
    same_op = incoming.fingerprint == active.fingerprint
    if incoming.holder != active.holder:
        return Result(403, "grant_replayed", active)
    if same_grant and not (same_key and same_op):
        return Result(403, "grant_replayed", active)
    if same_key and not same_op:
        return Result(409, "idempotency_key_reused", active)
    if not same_op:
        return Result(409, "action_conflict", active)
    if not known_active:
        return Result(503, "reconciliation_unavailable", active, retry_after_required=True)
    reason = "operation_in_flight" if same_grant else "action_in_flight"
    return Result(409, reason, active)


class RetryTests(unittest.TestCase):
    def test_neg10b_neg10f_neg10b(self):
        active = Binding()
        for grant, expected in [
            ("G", "operation_in_flight"),
            ("J", "action_in_flight"),
            ("G", "operation_in_flight"),
        ]:
            response = retry(active, Binding(grant=grant))
            self.assertEqual(response, Result(409, expected, Binding(), 0, False))
            active = response.reservation

    def test_request_keys_and_precedence(self):
        for incoming, http, reason in [
            (Binding(grant="J", request="Q"), 409, "action_in_flight"),
            (Binding(request="Q"), 403, "grant_replayed"),
            (Binding(fingerprint="K"), 403, "grant_replayed"),
            (Binding(grant="J", fingerprint="K"), 409, "idempotency_key_reused"),
            (Binding(grant="J", request="Q", fingerprint="K"), 409, "action_conflict"),
            (Binding(holder="X", grant="J", fingerprint="K"), 403, "grant_replayed"),
        ]:
            with self.subTest(incoming=incoming):
                self.assertEqual(retry(Binding(), incoming),
                                 Result(http, reason, Binding(), 0, False))

    def test_binding_before_reconciliation(self):
        response = retry(Binding(), Binding(request="Q"), known_active=False)
        self.assertEqual(response, Result(403, "grant_replayed", Binding(), 0, False))

    def test_outcome_unavailable(self):
        for grant in ("G", "J"):
            with self.subTest(grant=grant):
                response = retry(Binding(), Binding(grant=grant), known_active=False)
                self.assertEqual(response, Result(503, "reconciliation_unavailable",
                                                  Binding(), 0, True))


if __name__ == "__main__":
    unittest.main()
