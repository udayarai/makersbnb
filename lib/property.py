from datetime import datetime

class Property:
    
    def __init__(self, property_id, user_id, username, title, description, photo_id, price, address, city, votes, property_type, no_rooms, is_booked, created_at=None):
        self.property_id = property_id
        self.user_id = user_id
        self.username = username
        self.title = title
        self.description = description
        self.photo_id = photo_id
        self.price = price
        self.address = address
        self.city = city
        self.votes = votes
        self.property_type = property_type
        self.no_rooms = no_rooms
        self.is_booked = is_booked
        self.created_at = created_at or datetime.now()

    def __repr__(self):
        print({self.price})
        return f"Property({self.property_id}, {self.user_id}, {self.username}, {self.title}, {self.description}, {self.photo_id}, {self.price:.2f}, {self.address}, {self.city}, {self.votes}, {self.property_type}, {self.no_rooms}, {self.is_booked})"
    
    def __eq__(self, other):
        return self.__dict__ == other.__dict__
    
