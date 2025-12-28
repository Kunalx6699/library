# backend/profile.py

from flask import Blueprint, request, jsonify
from werkzeug.security import check_password_hash, generate_password_hash

from auth import token_required
from models import db, User

profile_bp = Blueprint("profile", __name__)


# ==============================
# Get Logged-in User Profile
# ==============================

@profile_bp.route("/api/profile", methods=["GET"])
@token_required()
def get_profile():
    user = request.current_user

    return jsonify({
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "role": user.role,
        "borrow_limit": user.borrow_limit,
        "active": user.active
    })


# ==============================
# Update Profile (Name / Email)
# ==============================

@profile_bp.route("/api/profile", methods=["PUT"])
@token_required()
def update_profile():
    user = request.current_user
    data = request.json

    if "name" in data:
        user.name = data["name"]

    if "email" in data:
        # prevent email duplication
        if User.query.filter(User.email == data["email"], User.id != user.id).first():
            return jsonify({"error": "Email already in use"}), 400
        user.email = data["email"]

    db.session.commit()
    return jsonify({"message": "Profile updated successfully"})


# ==============================
# Change Password
# ==============================

@profile_bp.route("/api/profile/password", methods=["PUT"])
@token_required()
def change_password():
    user = request.current_user
    data = request.json

    if not check_password_hash(user.password, data.get("current_password", "")):
        return jsonify({"error": "Current password is incorrect"}), 400

    user.password = generate_password_hash(data["new_password"])
    db.session.commit()

    return jsonify({"message": "Password updated successfully"})
