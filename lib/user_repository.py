# get_by_user_id()
from lib.user import User
import hashlib

class UserRepository:
    # We initialise with a database connection
    def __init__(self, connection):
        self._connection = connection

    # Retrieve all books
    def get_all_users(self):
        rows = self._connection.execute('SELECT * from users')
        users = []
        for row in rows:
            item = User(row["user_id"], row["first_name"], row["last_name"], row["email"], row["username"], row["password_hash"], row["phone_number"])
            users.append(item)
        return users

    # Find a single user by its id
    def find(self, user_id):
        rows = self._connection.execute(
            'SELECT * from users WHERE user_id = %s', [user_id])
        row = rows[0]
        return User(row["user_id"], row["first_name"], row["last_name"], row["email"], row["username"], row["password_hash"], row["phone_number"])

    def find_user_for_login(self, username, plain_password):
        rows = self._connection.execute(
            'SELECT * from users WHERE username = %s', [username])
        
        if not rows:
            return None  # user not found

        row = rows[0]
        
        user = User(
            row["user_id"],
            row["first_name"],
            row["last_name"],
            row["email"],
            row["username"],
            row["password_hash"],  # stored hash
            row["phone_number"],
            is_hashed=True, 
            is_logged=False
        )

        # print("DEBUG: stored hash in DB ->", user.password_hash)
        # print("DEBUG: hash of entered password ->", user._hash_password(plain_password))
        # print("DEBUG: raw entered password ->", plain_password)

        if user.verify_password(plain_password):
            self._connection.execute(
            'UPDATE users SET is_logged = TRUE WHERE username = %s', [username])
            user.is_logged = True
            return user
        else:
            return None
    
    # Create a new user
    def create(self, user):
        rows = self._connection.execute('INSERT INTO users (first_name, last_name, email, username, password_hash, phone_number) VALUES (%s, %s, %s, %s, %s, %s) RETURNING user_id', [
                                    user.first_name, user.last_name, user.email, user.username, user.password_hash, user.phone_number])
        row = rows[0]
        user.user_id = row["user_id"]
        return user
    
    def logout(self, username):
        self._connection.execute(
        'UPDATE users SET is_logged = FALSE WHERE username = %s', [username])
    
        rows = self._connection.execute(
            'SELECT * FROM users WHERE username = %s', [username])
        
        row = rows[0]
        return User(
            row["user_id"],
            row["first_name"],
            row["last_name"],
            row["email"],
            row["username"],
            row["password_hash"],
            row["phone_number"],
            is_hashed=True,
            is_logged=row["is_logged"]
        )

    



