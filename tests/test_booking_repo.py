from datetime import date
from lib.booking_model import Booking
from lib.booking_repo import BookingRepo
from lib.property_repo import PropertyRepo

"""
Test to request a booking
"""
def test_request_a_booking(db_connection):
    db_connection.seed('seeds/web_data.sql')
    property_repo = PropertyRepo(db_connection)
    booking_repo = BookingRepo(db_connection, property_repo)

    #Picking a property and dates from the seed data table
    user_id = 1
    property_id = 2  # Exists in seed
    start_date = date(2025, 12, 10)
    end_date = date(2025, 12, 15)

    # Creating a booking
    booking = booking_repo.create_booking(user_id, property_id, start_date, end_date)

    # Checking its values
    assert booking.user_id == user_id
    assert booking.property_id == property_id
    assert booking.booking_start_date == start_date
    assert booking.booking_end_date == end_date
    assert booking.num_of_nights == 5
    assert booking.total_price > 0

    # Checking that property is marked as booked
    prop = property_repo.get_by_property_id(property_id)
    assert prop.is_booked is True