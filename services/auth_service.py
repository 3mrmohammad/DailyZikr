import sqlite3

from repositories.user_repository import UserRepository
from utils.security import hash_password, verify_password
from utils.validators import validate_email


class AuthService:
    def __init__(self, user_repository=None):
        self.users = user_repository or UserRepository()

    def register(self, name, email, password):
        name, email = name.strip(), email.strip().lower()
        if not name or not email or not password:
            raise ValueError("Please complete all fields.")
        if not validate_email(email):
            raise ValueError("Please enter a valid email address.")
        if len(password) < 8:
            raise ValueError("Password must be at least 8 characters long.")
        if self.users.find_by_email(email):
            raise ValueError("An account with this email already exists.")
        try:
            return self.users.create(name, email, hash_password(password))
        except sqlite3.IntegrityError as error:
            raise ValueError("An account with this email already exists.") from error

    def login(self, email, password):
        if not email or not password:
            raise ValueError("Please enter your email and password.")
        user = self.users.find_by_email(email.strip().lower())
        if not user or not verify_password(password, user["password_hash"]):
            raise ValueError("Email or password is incorrect.")
        return user
