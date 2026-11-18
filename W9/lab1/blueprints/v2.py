from flask import Blueprint, jsonify

from .users_data import get_user

bp = Blueprint(
    "v2",
    __name__,
    url_prefix="/users"
)

@bp.route("/<int:uid>", methods=["GET"])
def get(uid):
    user = get_user(uid)

    if not user:
        return jsonify({"error": "nf"}), 404

    return jsonify({
        "id": uid,
        "full_name": f"{user['first_name']} {user['last_name']}",
        "email": user["email"]
    })