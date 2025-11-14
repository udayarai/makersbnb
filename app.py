import os
from flask import Flask, request, render_template, redirect, url_for, flash, session
from lib.database_connection import get_flask_database_connection
from lib.user_repository import UserRepository
from lib.user import User
from pydantic import ValidationError
from lib.validator import UserValidator, LoginValidator
from datetime import datetime
from lib.property_repo import *
from lib.booking_repo import *

# Create a new Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "super-secret-key")


# == Your Routes Here ==

# GET /index
# Returns the homepage
# Try it:
#   ; open http://localhost:5001/index

@app.context_processor
def inject_now():
    return {'now': datetime.now}

@app.context_processor
def inject_user():
    """Make user session data available in all templates"""
    first_name = session.get('first_name')
    return {
        'logged_in': 'user_id' in session,
        'user_id': session.get('user_id'),
        'username': session.get('username'),
        'first_name': first_name.capitalize() if first_name else None
    }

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
        manchester_properties=manchester_properties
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
    # Check if user is logged in
    if 'user_id' not in session:
        return redirect('/login')
    
    connection = get_flask_database_connection(app)
    connection.connect()

    property_repo = PropertyRepo(connection)
    repo = BookingRepo(connection, property_repo)
    
    # Get logged in user id from session
    logged_in_user_id = session['user_id']
    my_bookings = repo.get_bookings_by_user_id(logged_in_user_id)

    return render_template('mybookings.html', my_bookings=my_bookings)

@app.route('/booking/create', methods=['POST'])
def create_booking():
    # Check if user is logged in
    if 'user_id' not in session:
        return redirect('/login')
    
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
        
        # Create booking using repository
        connection = get_flask_database_connection(app)
        connection.connect()

        # Get logged in user id from session
        user_id = session['user_id']

        property_repo = PropertyRepo(connection)
        booking_repo = BookingRepo(connection, property_repo)
        
        booking = booking_repo.create_booking(
            user_id=user_id,
            property_id=property_id,
            booking_start_date=check_in_date,
            booking_end_date=check_out_date
        )
        
        return redirect('/mybookings')
        
    except ValueError as e:
        return f"Invalid date format: {str(e)}", 400
    except Exception as e:
        return f"Error creating booking: {str(e)}", 500


# GET /new
# Returns a form to create a new user
@app.route('/signup', methods=['GET'])
def get_new_user():
    return render_template('signup.html')

# POST /signup
# Creates a new user
@app.route('/signup', methods=['POST'])
def create_user():
    try:
        data = UserValidator(**request.form)
    except ValidationError as e:
        errors = e.errors()
        return render_template('signup.html', user=request.form, errors=["Please check your input"]), 400
    
    connection = get_flask_database_connection(app)
    repository = UserRepository(connection)

    first_name = request.form['first_name']
    last_name = request.form['last_name']
    email = request.form['email']
    username = request.form['username']
    password_hash = request.form['password_hash']
    phone_number = request.form['phone_number']

    try:
        user = User(None, first_name, last_name, email, username, password_hash, phone_number)
        user = repository.create(user)
        
        # Automatically log in the user after successful signup
        session['user_id'] = user.user_id
        session['username'] = user.username
        session['first_name'] = user.first_name
        
        return redirect(f"/")
    except Exception as e:
        # Handle database errors (e.g., duplicate username/email)
        error_message = str(e)
        if 'unique constraint' in error_message.lower() or 'duplicate' in error_message.lower():
            if 'username' in error_message.lower():
                errors = ["Username already exists. Please choose a different username."]
            elif 'email' in error_message.lower():
                errors = ["Email already exists. Please use a different email."]
            else:
                errors = ["This account already exists. Please try different credentials."]
        else:
            errors = ["An error occurred while creating your account. Please try again."]
        
        return render_template('signup.html', user=request.form, errors=errors), 400

# GET /loginpage
# Shows a login page
@app.route('/login', methods=['GET'])
def get_login_page():
    # user_id = session.get('user_id')
    # print(f"This is the user_id: {user_id}")
    # username = session.get('username')
    # print(username)
    return render_template('login.html')

# POST /login
# Redirects to a login page
@app.route('/login', methods=['POST'])
def login():
    try:
        data = LoginValidator(**request.form)
    except ValidationError as e:
        errors = e.errors()
        return render_template('login.html', user=request.form), 400
    
    connection = get_flask_database_connection(app)
    repository = UserRepository(connection)

    username = request.form['username']
    password = request.form['password']

    user = repository.find_user_for_login(username, password)
    if user:
        # Store user_id in session
        session['user_id'] = user.user_id
        session['username'] = user.username
        session['first_name'] = user.first_name
        return redirect(f"/")
    else:
        return render_template('login.html', user=request.form, errors=["Invalid username or password"]), 401


@app.route('/logout', methods=['GET'])
def logout():
    user_id = session.get('user_id')
    username = session.get('username')
    
    # updates DB
    if user_id:
        connection = get_flask_database_connection(app)
        repository = UserRepository(connection)
        repository.logout(username)  

    # Now clear the session
    session.pop('user_id', None)
    session.pop('username', None)
    session.pop('first_name', None)
    
    return redirect(url_for('get_index'))

if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))
