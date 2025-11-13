from datetime import *

class Booking:
    def __init__(self, booking_id, user_id, property_id, booking_start_date, booking_end_date, total_price, num_of_nights, created_at=None):
        self.booking_id = booking_id
        self.user_id = user_id
        self.property_id = property_id
        self.booking_start_date = booking_start_date
        self.booking_end_date = booking_end_date
        self.total_price = total_price
        self.num_of_nights = num_of_nights
        self.created_at = created_at or None

    def __repr__(self):
        return f"Booking({self.booking_id}, {self.user_id}, {self.property_id}, {self.booking_start_date}, {self.booking_end_date}, {self.total_price:.2f}, {self.num_of_nights})"
    
    def __eq__(self, other):
        return self.__dict__ == other.__dict__
    