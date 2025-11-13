import os
from datetime import datetime
from flask import Flask, request, render_template, redirect, url_for, flash
from lib.database_connection import get_flask_database_connection
from lib.property_repo import *
# Create a new Flask app
app = Flask(__name__)

# == Your Routes Here ==

# GET /index
# Returns the homepage
# Try it:
#   ; open http://localhost:5001/index
@app.route('/', methods=['GET'])
def get_index():
    # Creating a DB connection
    connection = get_flask_database_connection(app)
    connection.connect()
    
    # Creating a repo instance
    repo = PropertyRepo(connection)
    
    # Calling repository methods
    all_properties = repo.all()
    popular_properties = repo.all_from_most_popular_to_least()
    london_properties = repo.get_by_location("London")
    manchester_properties = repo.get_by_location("Manchester")
    # Passing into the template
    return render_template(
        'index.html',
        all_properties=all_properties,
        popular_properties=popular_properties,
        london_properties=london_properties,
        manchester_properties = manchester_properties
    )
    

@app.route('/property/<id>', methods=['GET'])
def property_page(id):
    connection = get_flask_database_connection(app)
    connection.connect()
    
    repo = PropertyRepo(connection)

    property = repo.get_by_property_id(id)
    return render_template('property.html', property=property)

@app.route('/mybookings', methods=['GET'])
def my_bookings():
    # connection = get_flask_database_connection(app)
    # connection.connect()

    # repo = PropertyRepo(connection)
    # logged_in_user_id = 1 # TODO: Get logged in user id from session

    # my_bookings = repo.get_bookings_by_user_id(logged_in_user_id)

    return render_template('mybookings.html')

"""
Expects: property_id, check_in_date, check_out_date, total_price, num_nights
Converts date strings to datetime objects for storage
Stores pricing information for the booking
Need to find a way to only allow booking if user is logged in
"""
@app.route('/booking/create', methods=['POST'])
def create_booking():
    try:
        property_id = request.form.get('property_id')
        check_in_str = request.form.get('check_in_date')
        check_out_str = request.form.get('check_out_date')
        total_price = request.form.get('total_price')
        num_nights = request.form.get('num_nights')
        
        # Validate required fields
        if not all([property_id, check_in_str, check_out_str]):
            return "Missing required fields", 400
        
        # Convert date strings to datetime objects
        check_in_date = datetime.strptime(check_in_str, '%Y-%m-%d')
        check_out_date = datetime.strptime(check_out_str, '%Y-%m-%d')
        
        # Validate dates
        if check_out_date <= check_in_date:
            return "Check-out date must be after check-in date", 400
        
        if check_in_date < datetime.now().replace(hour=0, minute=0, second=0, microsecond=0):
            return "Check-in date cannot be in the past", 400
        
        # Convert price fields to appropriate types
        total_price_value = float(total_price) if total_price else 0
        num_nights_value = int(num_nights) if num_nights else 0
        
        # TODO: When booking repository is created, use it here
        # Example:
        # connection = get_flask_database_connection(app)
        # connection.connect()
        # booking_repo = BookingRepo(connection)
        # booking = booking_repo.create(
        #     property_id=property_id,
        #     user_id=user_id
        #     check_in_date=check_in_date,
        #     check_out_date=check_out_date,
        #     total_price=total_price_value,
        #     num_nights=num_nights_value
        # )
        
        # For now, return success message with booking details
        return f"""
        <h1>Booking Successful!</h1>
        <p>Property ID: {property_id}</p>
        <p>Check-in: {check_in_date.strftime('%d %B %Y')}</p>
        <p>Check-out: {check_out_date.strftime('%d %B %Y')}</p>
        <p>Nights: {num_nights_value}</p>
        <p>Total Price: £{total_price_value:,.2f}</p>
        <a href="/">Back to Home</a>
        """
        
    except ValueError as e:
        return f"Invalid date format: {str(e)}", 400
    except Exception as e:
        return f"Error creating booking: {str(e)}", 500


# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))
