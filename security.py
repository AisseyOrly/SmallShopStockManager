"""Handles administrator accounts, password hashing, and authentication."""


import hashlib
import secrets
import hmac

from storage import StorageManager


class SecurityManager:

    def __init__(self):
        self.storage = StorageManager()

    def hash_password(self, password, salt=None):
        if salt is None:
            salt = secrets.token_hex(16)

        salt_bytes = salt.encode("utf-8")
        password_bytes = password.encode("utf-8")

        hashed_password = hashlib.pbkdf2_hmac(
            "sha256",
            password_bytes,
            salt_bytes,
            100000
        )

        return salt, hashed_password.hex()

    def create_user(self, username, password):
        users = self.storage.load_users()

        if any(user["username"] == username for user in users):
            raise ValueError("Username already exists.")

        salt, password_hash = self.hash_password(password)

        user = {
            "username": username,
            "salt": salt,
            "password_hash": password_hash
        }

        users.append(user)
        self.storage.save_users(users)

        return True

    def authenticate(self, username, password):
        users = self.storage.load_users()

        for user in users:
            if user["username"] == username:
                salt, password_hash = self.hash_password(
                    password,
                    user["salt"]
                )

                if hmac.compare_digest(
                    password_hash,
                    user["password_hash"]
                ):
                    return True

                return False

        return False