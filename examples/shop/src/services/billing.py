from datetime import date, timedelta
from src.repo.order_repo import get_order_total
from src.repo.invoice_repo import insert_invoice, mark_refunded
from src.shared.money import to_cents

PAYMENT_TERMS_DAYS = 14

def create_invoice_for_order(order_id):
    total = get_order_total(order_id)
    due = date.today() + timedelta(days=PAYMENT_TERMS_DAYS)
    return insert_invoice(order_id, to_cents(total), due)

def refund_invoice(invoice_id, reason):
    if not reason:
        raise ValueError("reason required")
    mark_refunded(invoice_id, reason)
