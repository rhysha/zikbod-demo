"""Stub refund module for demo purposes only. Not a real PSP integration."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
import uuid

from billing.charge import Charge


@dataclass
class Refund:
    id: str
    charge_id: str
    amount: int  # integer cents, matches Charge.amount's unit
    status: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


def _generate_refund_id() -> str:
    return f"re_{uuid.uuid4().hex[:16]}"


def process_refund(charge_id: str, amount: int) -> Refund:
    """Simulate refunding (part of) a previously processed Charge.

    `amount` must be an integer number of the smallest currency unit,
    consistent with Charge.amount. This is a stub: no network calls are
    made and no real money moves.
    """
    if not charge_id:
        raise ValueError("charge_id is required")
    if not isinstance(amount, int):
        raise TypeError("amount must be an int (smallest currency unit, e.g. cents)")
    if amount <= 0:
        raise ValueError("amount must be positive")

    return Refund(
        id=_generate_refund_id(),
        charge_id=charge_id,
        amount=amount,
        status="succeeded",
    )
