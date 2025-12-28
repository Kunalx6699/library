# backend/config.py

import os

# ==============================
# Base Directory
# ==============================

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


# ==============================
# Database Configuration
# ==============================

DB_NAME = "library.db"
SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BASE_DIR, DB_NAME)}"
SQLALCHEMY_TRACK_MODIFICATIONS = False


# ==============================
# Security & Authentication
# ==============================

SECRET_KEY = "library-management-secret-key"   # demo / academic use
JWT_EXPIRATION_HOURS = 8


# ==============================
# User Roles
# ==============================

ROLE_ADMIN = "admin"
ROLE_LIBRARIAN = "librarian"
ROLE_USER = "user"

ALLOWED_ROLES = {ROLE_ADMIN, ROLE_LIBRARIAN, ROLE_USER}


# ==============================
# Library Rules
# ==============================

DEFAULT_BORROW_LIMIT = 2
MAX_BORROW_LIMIT = 3

LOAN_PERIOD_DAYS = 14

FINE_PER_DAY = 2   # ₹2 per day (can be changed safely)


# ==============================
# Environment
# ==============================

DEBUG = True
