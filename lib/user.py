from datetime import datetime

class User:
    def __init__(self, user_id, first_name, last_name, email, username, password_hash, phone_number, created_at=None):
        self.user_id = user_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.username = username
        self.password_hash = password_hash
        self.phone_number = phone_number
        self.created_at = created_at or datetime.now()


    def __repr__(self):
        return f"User({self.user_id}, {self.first_name}, {self.last_name}, {self.email}, {self.username}, {self.password_hash}, {self.phone_number})"

    def __eq__(self, other):
        print(self.__dict__)
        print(other.__dict__)
        return self.__dict__ == other.__dict__
    


    
