from datetime import datetime
import hashlib

class User:
    def __init__(self, user_id, first_name, last_name, email, username, password_hash, phone_number, created_at=None, is_hashed=False, is_logged=False):
        self.user_id = user_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.username = username
        if is_hashed:
            self.password_hash = password_hash
        else:
            self.password_hash = self._hash_password(password_hash)
        self.phone_number = phone_number
        self.created_at = created_at or datetime.now()
        self.is_logged = is_logged

    def __repr__(self):
        return f"User({self.user_id}, {self.first_name}, {self.last_name}, {self.email}, {self.username}, {self.password_hash}, {self.phone_number})"

    def __eq__(self, other):
        if not isinstance(other, User):
            return False
        return (
            self.user_id == other.user_id and
            self.first_name == other.first_name and
            self.last_name == other.last_name and
            self.email == other.email and
            self.username == other.username and
            self.password_hash == other.password_hash and
            self.phone_number == other.phone_number
            
        )
    
    """Convert plain password into SHA-256 hash."""
    def _hash_password(self, password):
        return hashlib.sha256(password.encode('utf-8')).hexdigest()

    """Check if a provided password matches the stored hash."""
    def verify_password(self, plain_password):
        return self._hash_password(plain_password) == self.password_hash
    




    
