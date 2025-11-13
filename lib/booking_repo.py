from lib.booking_model import *
from datetime import datetime
from lib.property_repo import *
class BookingRepo:
    def __init__(self, connection, property_repo):
        self._connection = connection
        self._property_repo =property_repo

    def create_booking(self, user_id, property_id, booking_start_date, booking_end_date):
        """
        Calculate no. of nights
        """
        num_of_nights = (booking_end_date - booking_start_date).days
        if num_of_nights <= 0:
            raise ValueError("End date must be after start date")
        
        """
        Get property price per night
        """
        result = self._connection.execute("SELECT price FROM Properties WHERE property_id = %s", (property_id,))

        
        if not result:
            raise ValueError('Property not found')
        price_per_night = result[0]['price']

        total_price = price_per_night * num_of_nights

        """
        Insert booking into table
        """
        result = self._connection.execute(
            """INSERT INTO Bookings (user_id, property_id, booking_start_date, booking_end_date, total_price, num_of_nights)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING booking_id, created_at
            """,
            (user_id, property_id, booking_start_date, booking_end_date, total_price, num_of_nights)
        )
        booking_id = result[0]['booking_id']
        created_at = result[0]['created_at']
        
        """
        Call the is booked method on a specific property
        """
        self._property_repo.mark_as_booked(property_id, True)

        return Booking(
            booking_id=booking_id,
            user_id=user_id,
            property_id=property_id,
            booking_start_date= booking_start_date,
            booking_end_date=booking_end_date,
            total_price=total_price,
            num_of_nights=num_of_nights,
            created_at=created_at
        )