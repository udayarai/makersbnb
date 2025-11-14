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
    """
    Here we get all the bookings a user has made and sort them with the most upcoming
    """
    def get_bookings_by_user_id(self, user_id):
        query = """
            SELECT
            Bookings.booking_id,
            Bookings.user_id,
            Bookings.property_id,
            Bookings.booking_start_date,
            Bookings.booking_end_date,
            Bookings.total_price,
            Bookings.num_of_nights,
            Bookings.created_at,
            Properties.title,
            Properties.description,
            Properties.price,
            Properties.address,
            Properties.city,
            Properties.votes,
            Properties.property_type,
            Properties.no_rooms,
            Properties.is_booked,
            Properties.created_at AS property_created_at
        FROM Bookings
        JOIN Properties ON Bookings.property_id = Properties.property_id
        WHERE Bookings.user_id = %s
        ORDER BY Bookings.booking_start_date ASC
    """
        results = self._connection.execute(query, (user_id,))
        bookings = []
        #Creating a booking object
        for row in results:
            booking = Booking(
                booking_id=row['booking_id'],
                user_id=row['user_id'],
                property_id=row['property_id'],
                booking_start_date=row['booking_start_date'],
                booking_end_date=row['booking_end_date'],
                total_price=row['total_price'],
                num_of_nights=row['num_of_nights'],
                created_at=row['created_at']
            )


            #Attaching property info as an attribute to the booking

            # Get photo URLs for this property
            photo_query = """
                SELECT url FROM Photos 
                WHERE property_id = %s 
                ORDER BY photo_id
            """
            photo_results = self._connection.execute(photo_query, (row['property_id'],))
            photo_urls = [photo['url'] for photo in photo_results]

            #Attaching property info as an attribute to the booking

            booking.property = {
                'name': row['title'],
                'description': row['description'],
                'price': row['price'],
                'is_booked': row['is_booked'],
                'image_url': photo_urls
            }

            bookings.append(booking)
        return bookings