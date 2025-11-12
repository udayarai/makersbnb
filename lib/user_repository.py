# get_by_user_id()
from lib.user import User


class UserRepository:
    # We initialise with a database connection
    def __init__(self, connection):
        self._connection = connection

    # Retrieve all books
    def get_all_users(self):
        rows = self._connection.execute('SELECT * from users')
        users = []
        for row in rows:
            print(row["created_at"])
            item = User(row["user_id"], row["first_name"], row["last_name"], row["email"], row["username"], row["password_hash"], row["phone_number"])
            users.append(item)
        return users
    

    # Find a single user by its id
    def find(self, user_id):
        rows = self._connection.execute(
            'SELECT * from users WHERE user_id = %s', [user_id])
        row = rows[0]
        return User(row["user_id"], row["first_name"], row["last_name"], row["email"], row["username"], row["password_hash"], row["phone_number"])
    



