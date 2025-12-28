from flask import Blueprint, request, jsonify
from datetime import datetime, timedelta
from models import db, User, Book, Loan, Fine
from auth import token_required

loans_bp = Blueprint("loans", __name__)

# =========================
# ISSUE BOOK
# =========================
@loans_bp.route("/issue", methods=["POST"])
@token_required(["admin", "librarian"])
def issue_book():
    data = request.json

    user = User.query.get_or_404(data["user_id"])
    book = Book.query.get_or_404(data["book_id"])

    active_loans = Loan.query.filter_by(
        user_id=user.id,
        return_date=None
    ).count()

    if active_loans >= user.borrow_limit:
        return jsonify({"error": "Borrow limit reached"}), 400

    if book.available_quantity <= 0:
        return jsonify({"error": "Book not available"}), 400

    loan = Loan(
        user_id=user.id,
        book_id=book.id,
        issue_date=datetime.utcnow().date(),
        due_date=(datetime.utcnow() + timedelta(days=14)).date()
    )

    book.available_quantity -= 1

    db.session.add(loan)
    db.session.commit()

    return jsonify({"message": "Book issued"}), 201


# =========================
# RETURN BOOK
# =========================
@loans_bp.route("/return/<int:loan_id>", methods=["POST"])
@token_required(["admin", "librarian"])
def return_book(loan_id):
    loan = Loan.query.get_or_404(loan_id)

    if loan.return_date:
        return jsonify({"error": "Book already returned"}), 400

    loan.return_date = datetime.utcnow().date()
    book = Book.query.get(loan.book_id)
    book.available_quantity += 1

    overdue_days = (loan.return_date - loan.due_date).days
    if overdue_days > 0:
        fine = Fine(
            user_id=loan.user_id,
            loan_id=loan.id,
            amount=overdue_days * 5
        )
        db.session.add(fine)

    db.session.commit()
    return jsonify({"message": "Book returned"})
