from flask import Blueprint, request, jsonify
from src.services.billing import create_invoice_for_order, refund_invoice
from src.repo.order_repo import insert_order, get_order

bp = Blueprint("orders", __name__)

@bp.post("")
def create_order():
    body = request.get_json()
    if not body.get("items"):
        return jsonify(error="items required"), 400
    order_id = insert_order(body["customer_id"], body["items"])
    invoice_id = create_invoice_for_order(order_id)
    return jsonify(order_id=order_id, invoice_id=invoice_id), 201

@bp.get("/<int:order_id>")
def show_order(order_id):
    o = get_order(order_id)
    if o is None:
        return jsonify(error="not found"), 404
    return jsonify(o)

@bp.post("/invoices/<int:invoice_id>/refund")
def refund(invoice_id):
    body = request.get_json() or {}
    try:
        refund_invoice(invoice_id, body.get("reason"))
    except ValueError as e:
        return jsonify(error=str(e)), 400
    return "", 204
