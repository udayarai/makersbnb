import os
from flask import Flask, request, render_template, redirect
from lib.database_connection import get_flask_database_connection
from lib.user_repository import UserRepository
from lib.user import User
from pydantic import ValidationError
from lib.validator import UserValidator, LoginValidator


# Create a new Flask app
app = Flask(__name__)

# == Your Routes Here ==

# GET /index
# Returns the homepage
# Try it:
#   ; open http://localhost:5001/index
@app.route('/', methods=['GET'])
def get_index():
    return render_template('index.html')

# GET /new
# Returns a form to create a new user
@app.route('/newuser', methods=['GET'])
def get_new_user():
    return render_template('new_user.html')

# POST /signup
# Creates a new user
@app.route('/signup', methods=['POST'])
def create_user():
    try:
        data = UserValidator(**request.form)
    except ValidationError as e:
        errors = e.errors()
        return render_template('new_user.html', user=request.form), 400
    
    connection = get_flask_database_connection(app)
    repository = UserRepository(connection)

    first_name = request.form['first_name']
    last_name = request.form['last_name']
    email = request.form['email']
    username = request.form['username']
    password_hash = request.form['password_hash']
    phone_number = request.form['phone_number']

    user = User(None, first_name, last_name,email, username, password_hash, phone_number)
    user = repository.create(user)

    return redirect(f"/")

# GET /loginpage
# Shows a login page
@app.route('/loginpage', methods=['GET'])
def get_login_page():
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
        return redirect(f"/")
    else:
        return render_template('login.html', user=request.form, errors=["Invalid username or password"]), 401

if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))
