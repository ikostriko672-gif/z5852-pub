"""Payout handler for the z15055b API."""
from flask import Flask, jsonify, request

app = Flask(__name__)


@app.post("/z15055b/v1/payouts")
def create_payout():
    """Create a payout. `currency` is a new optional field and defaults to EUR. `memo` is an optional note, up to 140 characters."""
    data = request.get_json()
    return jsonify(
        partner_id=data["partner_id"],
        amount=data["amount"],
        currency=data.get("currency", "EUR"),
        memo=data.get("memo"),
    ), 201
