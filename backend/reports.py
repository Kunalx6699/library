# backend/reports.py

from datetime import date
from flask import Blueprint, jsonify

from models import User, Book, Loan
from auth import token_required
from config import ROLE_ADMIN, ROLE_LIBRARIAN

reports_bp = Blueprint("reports", __name__)


# ==============================
# Issued Books Report
# ==============================

@reports_bp.route("/api/reports/issued", methods=["GET"])
@token_required([ROLE_ADMIN, ROLE_LIBRARIAN])
def issued_books_report():
    loans = Loan.query.filter(Loan.return_date.is_(None)).all()

    return jsonify([
        {
            "loan_id": l.id,
            "user_id": l.user_id,
            "book_id": l.book_id,
            "issue_date": l.issue_date.isoformat(),
            "due_date": l.due_date.isoformat()
        }
        for l in loans
    ])


# ==============================
# Returned Books Report
# ==============================

@reports_bp.route("/api/reports/returned", methods=["GET"])
@token_required([ROLE_ADMIN, ROLE_LIBRARIAN])
def returned_books_report():
    loans = Loan.query.filter(Loan.return_date.isnot(None)).all()

    return jsonify([
        {
            "loan_id": l.id,
            "user_id": l.user_id,
            "book_id": l.book_id,
            "issue_date": l.issue_date.isoformat(),
            "return_date": l.return_date.isoformat()
        }
        for l in loans
    ])


# ==============================
# Overdue Books Report
# ==============================

@reports_bp.route("/api/reports/overdue", methods=["GET"])
@token_required([ROLE_ADMIN, ROLE_LIBRARIAN])
def overdue_books_report():
    loans = Loan.query.filter(
        Loan.return_date.is_(None),
        Loan.due_date < date.today()
    ).all()

    return jsonify([
        {
            "loan_id": l.id,
            "user_id": l.user_id,
            "book_id": l.book_id,
            "due_date": l.due_date.isoformat()
        }
        for l in loans
    ])


# ==============================
# User Borrowing History
# ==============================

@reports_bp.route("/api/reports/user/<int:user_id>", methods=["GET"])
@token_required([ROLE_ADMIN, ROLE_LIBRARIAN])
def user_history_report(user_id):
    loans = Loan.query.filter_by(user_id=user_id).all()

    return jsonify([
        {
            "loan_id": l.id,
            "book_id": l.book_id,
            "issue_date": l.issue_date.isoformat(),
            "due_date": l.due_date.isoformat(),
            "return_date": l.return_date.isoformat() if l.return_date else None
        }
        for l in loans
    ])
