from repositories.user_repository import UserRepository
from utils.security import hash_password, verify_password


class AuthService:
    def __init__(self, user_repository=None):
        self.users = user_repository or UserRepository()

    def register(self, name, email, password):
        name, email = name.strip(), email.strip().lower()
        if not name or not email or not password:
            raise ValueError("Please complete all fields.")
        if self.users.find_by_email(email):
            raise ValueError("An account with this email already exists.")
        return self.users.create(name, email, hash_password(password))

    def login(self, email, password):
        user = self.users.find_by_email(email.strip().lower())
        if not user or not verify_password(password, user["password_hash"]):
            raise ValueError("Email or password is incorrect.")
        return user
