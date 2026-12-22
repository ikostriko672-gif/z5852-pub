"""Payout handler for the z15055b API."""
from flask import Flask, jsonify, request

app = Flask(__name__)


@app.post("/z15055b/v1/payouts")
def create_payout():
    """Create a payout. `reference` is a new optional field echoed back in the response."""
    data = request.get_json()
    return jsonify(
        partner_id=data["partner_id"],
        amount=data["amount"],
        reference=data.get("reference"),
    ), 201
