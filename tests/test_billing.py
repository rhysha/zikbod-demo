from billing.charge import process_charge
from billing.refund import process_refund


def test_process_charge_returns_charge_with_int_amount_cents():
    charge = process_charge("cust_123", 1999, "usd")
    assert charge.customer_id == "cust_123"
    assert charge.amount == 1999
    assert isinstance(charge.amount, int)
    assert charge.status == "succeeded"


def test_process_refund_references_charge_id():
    charge = process_charge("cust_123", 500, "usd")
    refund = process_refund(charge.id, 500)
    assert refund.charge_id == charge.id
    assert refund.amount == 500
    assert refund.status == "succeeded"
