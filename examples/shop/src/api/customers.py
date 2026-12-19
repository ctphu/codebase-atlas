from flask import Blueprint, jsonify
from src.repo.customer_repo import find_customer
bp = Blueprint("customers", __name__)

@bp.get("/<int:cid>")
def show_customer(cid):
    return jsonify(find_customer(cid))
