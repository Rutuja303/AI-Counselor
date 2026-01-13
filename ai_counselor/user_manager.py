"""
User Management for AI Counselor
"""
import json
import os
import hashlib
from pathlib import Path
from typing import Optional, Dict
from datetime import datetime


class UserManager:
    """Manages user registration, login, and data storage"""

    def __init__(self, data_dir: str = "data/users"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.users_file = self.data_dir / "users.json"
        self.users = self._load_users()

    def _load_users(self) -> Dict:
        """Load users from file"""
        if self.users_file.exists():
            with open(self.users_file, 'r') as f:
                return json.load(f)
        return {}

    def _save_users(self):
        """Save users to file"""
        with open(self.users_file, 'w') as f:
            json.dump(self.users, f, indent=2)

    def _hash_password(self, password: str) -> str:
        """Hash password for storage"""
        return hashlib.sha256(password.encode()).hexdigest()

    def register_user(self, username: str, email: str, password: str) -> bool:
        """Register a new user"""
        if username in self.users:
            return False  # User already exists

        self.users[username] = {
            "email": email,
            "password_hash": self._hash_password(password),
            "created_at": datetime.now().isoformat(),
            "last_login": None
        }
        self._save_users()
        return True

    def authenticate_user(self, username: str, password: str) -> bool:
        """Authenticate a user"""
        if username not in self.users:
            return False

        stored_hash = self.users[username]["password_hash"]
        if self._hash_password(password) == stored_hash:
            self.users[username]["last_login"] = datetime.now().isoformat()
            self._save_users()
            return True
        return False

    def get_user_data_dir(self, username: str) -> Path:
        """Get the data directory for a user"""
        user_dir = self.data_dir / username
        user_dir.mkdir(exist_ok=True)
        return user_dir

    def user_exists(self, username: str) -> bool:
        """Check if user exists"""
        return username in self.users


# Global instance
user_manager = UserManager()
