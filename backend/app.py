# backend/app.py

from flask import Flask, request, jsonify
from datetime import datetime, timedelta

from config import (
    SQLALCHEMY_DATABASE_URI,
    SQLALCHEMY_TRACK_MODIFICATIONS,
    DEBUG,
    ROLE_ADMIN,
    ROLE_LIBRARIAN,
    ROLE_USER,
    LOAN_PERIOD_DAYS,
    FINE_PER_DAY
)

from models import db, User, Book, Loan, Fine, Request
from auth import register_user, login_user, token_required
from reports import reports_bp
from dashboard import dashboard_bp
from profile import profile_bp
from flask_cors import CORS
from routes.loans import loans_bp


# ==============================
# App Setup
# ==============================

app = Flask(__name__)
CORS(app)
app.config["SQLALCHEMY_DATABASE_URI"] = SQLALCHEMY_DATABASE_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = SQLALCHEMY_TRACK_MODIFICATIONS

db.init_app(app)

with app.app_context():
    db.create_all()


app.register_blueprint(dashboard_bp)

app.register_blueprint(reports_bp)

app.register_blueprint(profile_bp)

app.register_blueprint(loans_bp, url_prefix="/api/loans")

# ==============================
# Auth Routes
# ==============================

@app.route("/api/auth/register", methods=["POST"])
def api_register():
    data = request.json
    return register_user(data)


@app.route("/api/auth/login", methods=["POST"])
def api_login():
    data = request.json
    return login_user(data)


# ==============================
# User Management (Admin/Librarian)
# ==============================

@app.route("/api/users", methods=["GET"])
@token_required([ROLE_ADMIN, ROLE_LIBRARIAN])
def get_users():
    users = User.query.all()
    return jsonify([
        {
            "id": u.id,
            "name": u.name,
            "email": u.email,
            "role": u.role,
            "active": u.active,
            "borrow_limit": u.borrow_limit
        }
        for u in users
    ])


# ==============================
# Book Management (CRUD)
# ==============================

@app.route("/api/books", methods=["GET"])
@token_required()
def get_books():
    q = request.args.get("q")
    available = request.args.get("available")

    query = Book.query

    if q:
        query = query.filter(
            (Book.title.contains(q)) |
            (Book.author.contains(q)) |
            (Book.isbn.contains(q)) |
            (Book.category.contains(q))
        )

    if available == "true":
        query = query.filter(Book.available_quantity > 0)

    books = query.all()

    return jsonify([
        {
            "id": b.id,
            "title": b.title,
            "author": b.author,
            "isbn": b.isbn,
            "category": b.category,
            "publisher": b.publisher,
            "total_quantity": b.total_quantity,
            "available_quantity": b.available_quantity
        }
        for b in books
    ])


@app.route("/api/books", methods=["POST"])
@token_required([ROLE_ADMIN, ROLE_LIBRARIAN])
def add_book():
    data = request.json

    book = Book(
        title=data["title"],
        author=data["author"],
        isbn=data["isbn"],
        category=data.get("category"),
        publisher=data.get("publisher"),
        total_quantity=data["total_quantity"],
        available_quantity=data["total_quantity"]
    )

    db.session.add(book)
    db.session.commit()

    return jsonify({"message": "Book added"}), 201


@app.route("/api/books/<int:book_id>", methods=["PUT"])
@token_required([ROLE_ADMIN, ROLE_LIBRARIAN])
def update_book(book_id):
    book = Book.query.get_or_404(book_id)
    data = request.json

    for field in ["title", "author", "isbn", "category", "publisher"]:
        if field in data:
            setattr(book, field, data[field])

    db.session.commit()
    return jsonify({"message": "Book updated"})


@app.route("/api/books/<int:book_id>", methods=["DELETE"])
@token_required([ROLE_ADMIN])
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    db.session.delete(book)
    db.session.commit()
    return jsonify({"message": "Book deleted"})




# ==============================
# Book Requests / Reservations
# ==============================

@app.route("/api/requests", methods=["POST"])
@token_required([ROLE_USER])
def request_book():
    data = request.json

    request_entry = Request(
        user_id=request.current_user.id,
        book_id=data["book_id"]
    )

    db.session.add(request_entry)
    db.session.commit()

    return jsonify({"message": "Book requested"}), 201


@app.route("/api/requests", methods=["GET"])
@token_required([ROLE_ADMIN, ROLE_LIBRARIAN])
def view_requests():
    requests = Request.query.all()
    return jsonify([
        {
            "id": r.id,
            "user_id": r.user_id,
            "book_id": r.book_id,
            "status": r.status
        }
        for r in requests
    ])


# ==============================
# Run
# ==============================

if __name__ == "__main__":
    app.run(debug=DEBUG)
