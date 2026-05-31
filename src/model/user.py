from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from model.base import Entity


class User(UserMixin, Entity):
    """Application user authenticated through Flask-Login."""

    def __init__(self, name: str, email: str, password: str, is_admin: bool = False):
        super().__init__()
        self.name = name.strip()
        self.email = email.strip().lower()
        self.password_hash = generate_password_hash(password)
        self.is_admin = is_admin

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)
