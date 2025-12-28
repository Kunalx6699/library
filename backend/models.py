# backend/models.py

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

# ==============================
# User Model
# ==============================

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

    role = db.Column(db.String(20), nullable=False)   # admin / librarian / user
    active = db.Column(db.Boolean, default=True)

    borrow_limit = db.Column(db.Integer, nullable=False)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    # Relationships
    loans = db.relationship("Loan", backref="user", lazy=True)
    fines = db.relationship("Fine", backref="user", lazy=True)
    requests = db.relationship("Request", backref="user", lazy=True)

    def __repr__(self):
        return f"<User {self.id} - {self.email}>"


# ==============================
# Book Model
# ==============================

class Book(db.Model):
    __tablename__ = "books"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(150), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    isbn = db.Column(db.String(50), unique=True, nullable=False)

    category = db.Column(db.String(100))
    publisher = db.Column(db.String(100))

    total_quantity = db.Column(db.Integer, nullable=False)
    available_quantity = db.Column(db.Integer, nullable=False)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    loans = db.relationship("Loan", backref="book", lazy=True)
    requests = db.relationship("Request", backref="book", lazy=True)

    def __repr__(self):
        return f"<Book {self.id} - {self.title}>"


# ==============================
# Loan Model
# ==============================

class Loan(db.Model):
    __tablename__ = "loans"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    book_id = db.Column(
        db.Integer,
        db.ForeignKey("books.id"),
        nullable=False
    )

    issue_date = db.Column(db.Date, nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    return_date = db.Column(db.Date, nullable=True)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    fine = db.relationship(
        "Fine",
        backref="loan",
        uselist=False
    )

    def __repr__(self):
        return f"<Loan {self.id} | User {self.user_id} | Book {self.book_id}>"


# ==============================
# Fine Model
# ==============================

class Fine(db.Model):
    __tablename__ = "fines"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    loan_id = db.Column(
        db.Integer,
        db.ForeignKey("loans.id"),
        nullable=False,
        unique=True
    )

    amount = db.Column(db.Float, nullable=False)
    paid = db.Column(db.Boolean, default=False)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    def __repr__(self):
        return f"<Fine {self.id} - ₹{self.amount}>"


# ==============================
# Book Request / Reservation Model
# ==============================

class Request(db.Model):
    __tablename__ = "requests"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    book_id = db.Column(
        db.Integer,
        db.ForeignKey("books.id"),
        nullable=False
    )

    status = db.Column(
        db.String(20),
        default="pending"  # pending / approved / cancelled
    )

    requested_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    def __repr__(self):
        return f"<Request {self.id} | Book {self.book_id}>"
