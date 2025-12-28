# backend/dashboard.py

from datetime import date
from flask import Blueprint, jsonify

from models import db, User, Book, Loan
from auth import token_required
from config import ROLE_ADMIN, ROLE_LIBRARIAN

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/api/dashboard", methods=["GET"])
@token_required([ROLE_ADMIN, ROLE_LIBRARIAN])
def dashboard_stats():
    # Total books (physical count)
    total_books = db.session.query(
        db.func.sum(Book.total_quantity)
    ).scalar() or 0

    # Available books
    available_books = db.session.query(
        db.func.sum(Book.available_quantity)
    ).scalar() or 0

    # Issued books
    issued_books = total_books - available_books

    # Total registered users
    total_users = User.query.count()

    # Overdue loans
    overdue_books = Loan.query.filter(
        Loan.return_date.is_(None),
        Loan.due_date < date.today()
    ).count()

    return jsonify({
        "total_books": total_books,
        "available_books": available_books,
        "issued_books": issued_books,
        "total_users": total_users,
        "overdue_books": overdue_books
    })
