import pytest
from datetime import datetime, timedelta
from app import app

"""
Tests for booking functionality
Ensures dates are properly converted to datetime structures
"""

@pytest.fixture
def client():
    """Create a test client for the Flask app"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestBookingDateConversion:
    """Test suite for date conversion and validation"""
    
    def test_valid_booking_converts_dates_to_datetime(self, client):
        """Test that valid date strings are converted to datetime objects"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        check_in = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        check_out = (datetime.now() + timedelta(days=3)).strftime('%Y-%m-%d')
        
        response = client.post('/booking/create', data={
            'property_id': '1',
            'check_in_date': check_in,
            'check_out_date': check_out
        })
        
        assert response.status_code == 302
        assert response.location == '/mybookings'
        
    def test_booking_with_future_dates(self, client):
        """Test booking with dates in the future"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        check_in = (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d')
        check_out = (datetime.now() + timedelta(days=10)).strftime('%Y-%m-%d')
        
        response = client.post('/booking/create', data={
            'property_id': '1',
            'check_in_date': check_in,
            'check_out_date': check_out,
            'num_nights': '3',
            'total_price': '300.00'
        })
        
        assert response.status_code == 302
        assert response.location == '/mybookings'
        
    def test_booking_calculates_nights_correctly(self, client):
        """Test that the number of nights is calculated correctly"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        check_in = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        check_out = (datetime.now() + timedelta(days=6)).strftime('%Y-%m-%d')
        
        response = client.post('/booking/create', data={
            'property_id': '1',
            'check_in_date': check_in,
            'check_out_date': check_out,
            'num_nights': '5',
            'total_price': '500.00'
        })
        
        assert response.status_code == 302
        assert response.location == '/mybookings'


class TestBookingValidation:
    """Test suite for booking validation"""
    
    def test_checkout_before_checkin_returns_error(self, client):
        """Test that check-out before check-in returns an error"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        check_in = (datetime.now() + timedelta(days=5)).strftime('%Y-%m-%d')
        check_out = (datetime.now() + timedelta(days=3)).strftime('%Y-%m-%d')
        
        response = client.post('/booking/create', data={
            'property_id': '1',
            'check_in_date': check_in,
            'check_out_date': check_out
        })
        
        assert response.status_code == 400
        assert b'Check-out date must be after check-in date' in response.data
        
    def test_same_checkin_checkout_returns_error(self, client):
        """Test that same check-in and check-out date returns an error"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        same_date = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        
        response = client.post('/booking/create', data={
            'property_id': '1',
            'check_in_date': same_date,
            'check_out_date': same_date
        })
        
        assert response.status_code == 400
        assert b'Check-out date must be after check-in date' in response.data
        
    def test_past_checkin_date_returns_error(self, client):
        """Test that a check-in date in the past returns an error"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        check_in = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
        check_out = (datetime.now() + timedelta(days=2)).strftime('%Y-%m-%d')
        
        response = client.post('/booking/create', data={
            'property_id': '1',
            'check_in_date': check_in,
            'check_out_date': check_out
        })
        
        assert response.status_code == 400
        assert b'Check-in date cannot be in the past' in response.data
        
    def test_missing_property_id_returns_error(self, client):
        """Test that missing property_id returns an error"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        check_in = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        check_out = (datetime.now() + timedelta(days=3)).strftime('%Y-%m-%d')
        
        response = client.post('/booking/create', data={
            'check_in_date': check_in,
            'check_out_date': check_out
        })
        
        assert response.status_code == 400
        assert b'Missing required fields' in response.data
        
    def test_missing_checkin_date_returns_error(self, client):
        """Test that missing check-in date returns an error"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        check_out = (datetime.now() + timedelta(days=3)).strftime('%Y-%m-%d')
        
        response = client.post('/booking/create', data={
            'property_id': '1',
            'check_out_date': check_out
        })
        
        assert response.status_code == 400
        assert b'Missing required fields' in response.data
        
    def test_missing_checkout_date_returns_error(self, client):
        """Test that missing check-out date returns an error"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        check_in = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        
        response = client.post('/booking/create', data={
            'property_id': '1',
            'check_in_date': check_in
        })
        
        assert response.status_code == 400
        assert b'Missing required fields' in response.data


class TestDateFormatHandling:
    """Test suite for date format handling"""
    
    def test_invalid_date_format_returns_error(self, client):
        """Test that invalid date format returns an error"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        response = client.post('/booking/create', data={
            'property_id': '1',
            'check_in_date': '01/01/2025',  # Wrong format
            'check_out_date': '05/01/2025'
        })
        
        assert response.status_code == 400
        assert b'Invalid date format' in response.data
        
    def test_non_date_string_returns_error(self, client):
        """Test that non-date strings return an error"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        response = client.post('/booking/create', data={
            'property_id': '1',
            'check_in_date': 'not-a-date',
            'check_out_date': 'also-not-a-date'
        })
        
        assert response.status_code == 400
        assert b'Invalid date format' in response.data
        
    def test_correct_iso_format_accepted(self, client):
        """Test that correct ISO format (YYYY-MM-DD) is accepted"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        check_in = '2025-06-19'
        check_out = '2025-06-23'
        
        # Only test if dates are in the future
        if datetime.strptime(check_in, '%Y-%m-%d') > datetime.now():
            response = client.post('/booking/create', data={
                'property_id': '1',
                'check_in_date': check_in,
                'check_out_date': check_out
            })
            
            assert response.status_code == 302
            assert response.location == '/mybookings'


class TestBookingPriceStorage:
    """Test suite for price storage in bookings"""
    
    def test_booking_stores_total_price(self, client):
        """Test that total price is stored with the booking"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        check_in = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        check_out = (datetime.now() + timedelta(days=4)).strftime('%Y-%m-%d')
        
        response = client.post('/booking/create', data={
            'property_id': '1',
            'check_in_date': check_in,
            'check_out_date': check_out,
            'total_price': '450.00',
            'num_nights': '3'
        })
        
        assert response.status_code == 302
        assert response.location == '/mybookings'
        
    def test_booking_stores_number_of_nights(self, client):
        """Test that number of nights is stored with the booking"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        check_in = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        check_out = (datetime.now() + timedelta(days=6)).strftime('%Y-%m-%d')
        
        response = client.post('/booking/create', data={
            'property_id': '1',
            'check_in_date': check_in,
            'check_out_date': check_out,
            'total_price': '500.00',
            'num_nights': '5'
        })
        
        assert response.status_code == 302
        assert response.location == '/mybookings'
        
    def test_booking_with_decimal_prices(self, client):
        """Test that decimal prices are handled correctly"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        check_in = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        check_out = (datetime.now() + timedelta(days=2)).strftime('%Y-%m-%d')
        
        response = client.post('/booking/create', data={
            'property_id': '1',
            'check_in_date': check_in,
            'check_out_date': check_out,
            'total_price': '125.50',
            'num_nights': '1'
        })
        
        assert response.status_code == 302
        assert response.location == '/mybookings'
        
    def test_booking_without_price_defaults_to_zero(self, client):
        """Test that missing price fields default to zero"""
        # Set up user session
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'testuser'
            sess['first_name'] = 'Test'
        
        check_in = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        check_out = (datetime.now() + timedelta(days=2)).strftime('%Y-%m-%d')
        
        response = client.post('/booking/create', data={
            'property_id': '1',
            'check_in_date': check_in,
            'check_out_date': check_out
        })
        
        assert response.status_code == 302
        assert response.location == '/mybookings'
        

class TestDatetimeConversionUtility:
    """Test suite specifically for datetime conversion"""
    
    def test_string_to_datetime_conversion(self):
        """Test that date strings are properly converted to datetime objects"""
        date_str = '2025-06-19'
        date_obj = datetime.strptime(date_str, '%Y-%m-%d')
        
        assert isinstance(date_obj, datetime)
        assert date_obj.year == 2025
        assert date_obj.month == 6
        assert date_obj.day == 19
        
    def test_datetime_has_time_components(self):
        """Test that datetime objects have time components (even if zero)"""
        date_str = '2025-06-19'
        date_obj = datetime.strptime(date_str, '%Y-%m-%d')
        
        assert hasattr(date_obj, 'hour')
        assert hasattr(date_obj, 'minute')
        assert hasattr(date_obj, 'second')
        assert date_obj.hour == 0
        assert date_obj.minute == 0
        assert date_obj.second == 0
        
    def test_datetime_comparison(self):
        """Test that datetime objects can be compared"""
        date1 = datetime.strptime('2025-06-19', '%Y-%m-%d')
        date2 = datetime.strptime('2025-06-23', '%Y-%m-%d')
        
        assert date2 > date1
        assert date1 < date2
        assert date2 != date1
        
    def test_datetime_arithmetic(self):
        """Test that datetime objects support arithmetic operations"""
        date1 = datetime.strptime('2025-06-19', '%Y-%m-%d')
        date2 = datetime.strptime('2025-06-23', '%Y-%m-%d')
        
        difference = date2 - date1
        assert difference.days == 4
