"""Stub billing module for demo purposes only.

Not connected to any real payment service provider (PSP). All functions
here are fakes that simulate the shape of a charge-processing API.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
import itertools
import uuid

# NOTE: amount is stored as an int, in the smallest currency unit (cents
# for USD, pence for GBP, etc). This avoids floating point rounding errors
# in stored money values. Any change to this representation (e.g. switching
# to a float / decimal, or to major units) changes the on-disk/DB shape of
# every existing Charge record.
_STATUSES = ("pending", "succeeded", "failed", "refunded")


@dataclass
class Charge:
    id: str
    customer_id: str
    amount: int  # integer cents, e.g. 1999 == $19.99
    currency: str
    status: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


def _generate_charge_id() -> str:
    return f"ch_{uuid.uuid4().hex[:16]}"


def process_charge(customer_id: str, amount: int, payment_method_type: str, currency: str = "usd") -> Charge:
    """Simulate processing a charge for a customer.

    `amount` must be an integer number of the smallest currency unit
    (e.g. cents for USD). This is a stub: no network calls are made and
    no real money moves.
    """
    if not customer_id:
        raise ValueError("customer_id is required")
    if not isinstance(amount, int):
        raise TypeError("amount must be an int (smallest currency unit, e.g. cents)")
    if amount <= 0:
        raise ValueError("amount must be positive")
    if payment_method_type not in ("card", "bank_transfer", "wallet"):
        raise ValueError("payment_method_type must be one of: card, bank_transfer, wallet")

    charge = Charge(
        id=_generate_charge_id(),
        customer_id=customer_id,
        amount=amount,
        currency=currency.lower(),
        status="succeeded",
    )
    return charge
