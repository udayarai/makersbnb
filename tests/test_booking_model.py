from datetime import date
from lib.booking_model import Booking

"""
Booking constructs with all of the values from the init function
"""

def test_booking_construct():
    booking = Booking(1, 2, 3, date(2025, 12, 2), date(2025, 12, 5), 600.00, 3)

    assert booking.booking_id == 1
    assert booking.user_id == 2
    assert booking.property_id == 3
    assert booking.booking_start_date == date(2025, 12, 2)
    assert booking.booking_end_date == date(2025, 12, 5)
    assert booking.total_price == 600.00
    assert booking.num_of_nights == 3

"""
Booking class formatting
"""
def test_booking_formatting():
    booking = Booking(1, 2, 3, date(2025, 12, 2), date(2025, 12, 5), 600.00, 3)
    assert str(booking) == 'Booking(1, 2, 3, 2025-12-02, 2025-12-05, 600.00, 3)'

"""
Booking clas equality
"""
def test_if_bookings_are_equal():
    booking_1 = Booking(1, 2, 3, date(2025, 12, 2), date(2025, 12, 5), 600.00, 3)
    booking_2 = Booking(1, 2, 3, date(2025, 12, 2), date(2025, 12, 5), 600.00, 3)
    assert booking_1 == booking_2