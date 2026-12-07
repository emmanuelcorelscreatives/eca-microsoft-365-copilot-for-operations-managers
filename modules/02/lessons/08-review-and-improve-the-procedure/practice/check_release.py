"""Synthetic decision-table test, not an OrderFlow integration or policy engine."""
from decimal import Decimal

def may_release(*, amount, override, decision, recorded, authorized, same_order_version, eligible=True, payment_hold=False, stock=True, address=True, system=True, priority=False, notified=False):
    if not all(type(v) is bool for v in [override, recorded, authorized, same_order_version, eligible, payment_hold, stock, address, system, priority, notified]):
        return False
    try:
        value = Decimal(str(amount))
        if not value.is_finite() or value < 0:
            return False
    except ArithmeticError:
        return False
    if not eligible or payment_hold or not stock or not address or not system or (priority and not notified):
        return False
    if value > 5000 or override:
        return decision == "Approved" and recorded and authorized and same_order_version
    return True

def main():
    base = dict(amount=6000, override=False, decision="Approved", recorded=True, authorized=True, same_order_version=True)
    cases = [("explicit current authorized approval", {}, True),
        ("recorded rejection", {"decision":"Rejected"}, False),
        ("pending", {"decision":"Pending"}, False),
        ("missing outcome", {"decision":None}, False),
        ("not recorded", {"recorded":False}, False),
        ("wrong role", {"authorized":False}, False),
        ("wrong order or version", {"same_order_version":False}, False),
        ("notification is not approval", {"decision":"Rejected", "priority":True,"notified":True}, False),
        ("missing priority notification", {"priority":True}, False),
        ("payment hold despite approval", {"payment_hold":True}, False),
        ("unallocated stock", {"stock":False}, False),
        ("incomplete address", {"address":False}, False),
        ("offline release prohibited", {"system":False}, False),
        ("ineligible", {"eligible":False}, False),
        ("manual override below threshold", {"amount":100,"override":True,"decision":"Rejected"}, False),
        ("exact threshold no override", {"amount":5000,"decision":None,"recorded":False}, True),
        ("over threshold missing approval", {"amount":"5000.01","decision":None}, False),
        ("negative amount unknown treatment", {"amount":-1}, False),
        ("missing amount", {"amount":None}, False),
        ("nonfinite amount", {"amount":"NaN"}, False),
        ("text flag is not confirmation", {"authorized":"yes"}, False)]
    for name, change, expected in cases:
        actual = may_release(**(base | change))
        assert actual is expected, (name, actual, expected)
    # Reproduce the original ambiguous reading: a recorded rejection passes a presence-only gate.
    recorded_rejection = base | {"decision":"Rejected"}
    assert recorded_rejection["recorded"] and not may_release(**recorded_rejection)
    print(f"PASS: {len(cases)} decision cases and recorded-rejection regression. Synthetic reference only.")

if __name__ == "__main__":
    main()
