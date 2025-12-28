# backend/auth.py

import jwt
from datetime import datetime, timedelta
from functools import wraps

from flask import request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

from config import SECRET_KEY, JWT_EXPIRATION_HOURS, ALLOWED_ROLES
from models import db, User
from functools import wraps
from flask import jsonify


# ==============================
# JWT Utilities
# ==============================

def generate_token(user):
    payload = {
        "user_id": user.id,
        "role": user.role,
        "exp": datetime.utcnow() + timedelta(hours=JWT_EXPIRATION_HOURS)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return token


def decode_token(token):
    return jwt.decode(token, SECRET_KEY, algorithms=["HS256"])


# ==============================
# Authorization Decorator
# ==============================

def token_required(allowed_roles=None):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            auth_header = request.headers.get("Authorization")

            if not auth_header:
                return jsonify({"error": "Authorization token missing"}), 401

            try:
                token = auth_header.split(" ")[1]  # Bearer <token>
                data = decode_token(token)
                user = User.query.get(data["user_id"])

                if not user or not user.active:
                    return jsonify({"error": "Invalid or inactive user"}), 401

                if allowed_roles and user.role not in allowed_roles:
                    return jsonify({"error": "Access denied"}), 403

                request.current_user = user

            except jwt.ExpiredSignatureError:
                return jsonify({"error": "Token expired"}), 401
            except Exception:
                return jsonify({"error": "Invalid token"}), 401

            return f(*args, **kwargs)
        return wrapper
    return decorator


# ==============================
# Auth Services (Logic Only)
# ==============================

def register_user(data):
    if data.get("role") not in ALLOWED_ROLES:
        return {"error": "Invalid role"}, 400

    if User.query.filter_by(email=data["email"]).first():
        return {"error": "User already exists"}, 400

    user = User(
        name=data["name"],
        email=data["email"],
        password=generate_password_hash(data["password"]),
        role=data["role"],
        borrow_limit=data.get("borrow_limit", 2),
        active=True
    )

    db.session.add(user)
    db.session.commit()

    return {"message": "User registered successfully"}, 201


def login_user(data):
    user = User.query.filter_by(email=data["email"]).first()

    if not user or not check_password_hash(user.password, data["password"]):
        return {"error": "Invalid credentials"}, 401

    token = generate_token(user)

    return {
        "token": token,
        "role": user.role,
        "user_id": user.id
    }, 200

