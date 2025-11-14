# MakersBnB Python Project Seed

This repo contains the seed codebase for the MakersBnB project in Python (using 
Flask and Pytest).

Someone in your team should fork this seed repo to their GitHub account.
Everyone in the team should then clone this fork to their local machine to work on it.

> NOTE: If you encounter a `ModuleNotFound` error, deactivate and then reactivate your virtual env. If that doesn't help, please reach out to your coach.

## Setup

```shell
# Set up the virtual environment
; python -m venv makersbnb-venv

# Activate the virtual environment
; source makersbnb-venv/bin/activate 

# Install dependencies
(makersbnb-venv); pip install -r requirements.txt

# Install the virtual browser we will use for testing
(makersbnb-venv); playwright install
# If you have problems with the above, contact your coach

# Create a test and development database
(makersbnb-venv); createdb YOUR_PROJECT_NAME
(makersbnb-venv); createdb YOUR_PROJECT_NAME_TEST

# Open lib/database_connection.py and change the database names
(makersbnb-venv); open lib/database_connection.py

# Run the tests (with extra logging)
(makersbnb-venv); pytest -sv

# Run the app
(makersbnb-venv); python app.py

# Now visit http://localhost:5001/index in your browser
```

#
# MakersBnB - Documentation
## Project Overview

MakersBnB project contains a backend for a property rental platform similar to Airbnb.
It uses Python classes (“models”) to represent data and “repositories” to interact with the database.

Program uses these technologies:
- Flask (Backend)
- Python (Backend)
- hashlib library (Backend)
- datetime library (Backend)
- HTML (Frontend)
- CSS (Frontend)

Program has these main models and repositories:

### Models

- User
- Property
- Booking
- Photo

### Repositories
- UserRepository
- PropertyRepo
- BookingRepo

Each repository handles database operations (CRUD), and each model represents a table row.

## 1. User Model (user.py)
### Purpose:
Represents a user in the system.

### Fields:

| Field         | Description              |
|---------------|---------------------------|
| user_id       | Unique ID of user         |
| first_name    | First name                |
| last_name     | Last name                 |
| email         | Email address             |
| username      | Login username            |
| password_hash | SHA-256 hashed password   |
| phone_number	| User phone                |
| created_at	| Auto timestamp (defaults to datetime.now())
| is_logged	    | True if user is logged in (default is False)

### Key Features:
- Automatically hashes passwords using SHA-256.
- Passwords can be verified using verify_password().
- Users compare equal (==) if all main fields match (ignores timestamps).

## 2. User Repository (user_repository.py)
### Purpose:

Handles all user-related database operations.

### Main Methods:

 Method                         | Description                                   |
|--------------------------------|-----------------------------------------------|
| get_all_users()                | Returns a list of all User objects            |
| find(user_id)                  | Get a user by ID                              |
| find_user_for_login(username, password) | Authenticates a user                  |
| create(user)                   | Inserts a user into DB and returns it with ID |
| logout(username)               | Logs out a user in DB                         |

### Example:
``` python
repo = UserRepository(connection)
all_users = repo.get_all_users()
found = repo.find(3)
user = repo.find_user_for_login("alice1", "mypassword")
```

## 3. Property Model (property.py)
### Purpose:

Represents a property posted on the platform.

### Fields:
| Field         | Description                                   |
|---------------|-----------------------------------------------|
| property_id   | Unique ID                                     |
| user_id       | User who listed the property                  |
| title         | Property title                                |
| description   | Description text                              |
| photo_id      | Placeholder for photo linking                 |
| price         | Price per night                               |
| address       | Street address                                |
| city          | City                                          |
| votes         | Popularity rating                             |
| property_type | e.g., apartment, house                        |
| no_rooms      | Number of rooms                               |
| is_booked     | Boolean                                       |
| created_at    | Optional timestamp                            |
| photo_urls    | Added dynamically when joining with Photos    |

### Example:
```python
property = Property(1, 3, "Cosy flat", "Near station", None, 95, "5 Street", "London", 10, "apartment", 2, False)
```

## 4. Property Repository (property_repo.py)
### Purpose:

Retrieves properties from the database, including joined photo URLs.

### Main Methods:
| Method                              | Description                               |
|-------------------------------------|-------------------------------------------|
| all()                                | Returns every property with its photo URLs|
| get_by_property_id(id)               | Returns one property + photos             |
| get_by_location(city)                | All properties in a location              |
| all_from_most_popular_to_least()     | Sorted by votes                            |
| mark_as_booked(id, bool)             | Updates booking status                     |


### Example:
```python
repo = PropertyRepo(connection)
properties = repo.all()
london_props = repo.get_by_location("London")
```

## 5. Booking Model (booking_model.py)
### Purpose:

Represents a booking made by a user for a property.

### Fields:
| Field             | Description               |
|------------------|---------------------------|
| booking_id        | Unique ID                 |
| user_id           | User making booking       |
| property_id       | Property booked           |
| booking_start_date| Start date                |
| booking_end_date  | End date                  |
| total_price       | Final calculated price    |
| num_of_nights     | Number of nights          |
| created_at        | Optional timestamp        |



### Example:
```python
booking = Booking(1, 2, 5, date(2025,1,10), date(2025,1,15), 500, 5)
```

## 6. Booking Repository (booking_repo.py)
### Purpose:

Handles everything related to bookings, including:
- Creating a booking
- Calculating total price and nights
- Marking properties as booked
- Retrieving all bookings for a user

This repository depends on the PropertyRepo so that it can update a property’s is_booked status.


### Main Methods:
| Method                                                    | Description                                                                                          |
|-----------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| create_booking(user_id, property_id, start_date, end_date)| Creates a booking for a user, calculates total price, updates property as booked, and returns a Booking object |
| get_bookings_by_user_id(user_id)                          | Returns all bookings for a specific user, sorted by start date, with property info attached         |



### Example:
```python
from lib.booking_repo import BookingRepo
from lib.property_repo import PropertyRepo

property_repo = PropertyRepo(connection)
booking_repo = BookingRepo(connection, property_repo)

# Create a booking
booking = booking_repo.create_booking(
    user_id=1,
    property_id=10,
    booking_start_date=date(2025, 3, 10),
    booking_end_date=date(2025, 3, 13)
)

# Get all bookings for a user
user_bookings = booking_repo.get_bookings_by_user_id(1)
for b in user_bookings:
    print(b.booking_start_date, b.booking_end_date, b.property["name"])

```

## 7. Photo Model (photo.py)
### Purpose:
Represents photos attached to properties.
Each photo is linked to a property and stores its URL.

### Fields:
| Attribute    | Type | Description                         |
|--------------|------|-------------------------------------|
| id           | int  | Unique ID for the photo             |
| property_id  | int  | ID of the property the photo belongs to |
| url          | str  | URL of the photo file               |



### Example:
```python
from lib.photo import Photo

# Create a new photo
photo = Photo(id=1, property_id=10, url="https://example.com/photo1.jpg")

# Print it
print(photo)  
# Output: Photo(1, 10, https://example.com/photo1.jpg)

# Compare two photos
photo2 = Photo(1, 10, "https://example.com/photo1.jpg")
print(photo == photo2)  # True

```

## 8. PostgreSQL Schema
```
# Database Schema

## Users Table
| Column        | Type          | Constraints                  |
|---------------|---------------|-----------------------------|
| user_id       | SERIAL        | PRIMARY KEY                 |
| first_name    | VARCHAR(255)  |                             |
| last_name     | VARCHAR(255)  |                             |
| email         | VARCHAR(255)  | UNIQUE                      |
| username      | VARCHAR(255)  | UNIQUE                      |
| password_hash | VARCHAR(255)  |                             |
| phone_number  | VARCHAR(20)   |                             |
| created_at    | TIMESTAMP     | DEFAULT NOW()               |
| is_logged     | BOOLEAN       |                             |

---

## Properties Table
| Column        | Type             | Constraints                                    |
|---------------|------------------|------------------------------------------------|
| property_id   | SERIAL           | PRIMARY KEY                                    |
| user_id       | INTEGER          | NOT NULL, FOREIGN KEY REFERENCES Users(user_id)|
| title         | VARCHAR(255)     |                                                |
| description   | VARCHAR(255)     |                                                |
| price         | DOUBLE PRECISION |                                                |
| address       | VARCHAR(255)     |                                                |
| city          | VARCHAR(255)     |                                                |
| votes         | INTEGER          | DEFAULT 0                                      |
| property_type | TEXT             |                                                |
| no_rooms      | INTEGER          |                                                |
| is_booked     | BOOLEAN          | DEFAULT FALSE                                  |
| created_at    | TIMESTAMP        | DEFAULT NOW()                                  |

---

## 3. Photos Table
| Column       | Type          | Constraints                                 |
|--------------|---------------|---------------------------------------------|
| photo_id     | SERIAL        | PRIMARY KEY                                 |
| property_id  | INTEGER       | NOT NULL, FOREIGN KEY REFERENCES Properties(property_id) ON DELETE CASCADE |
| url          | VARCHAR(255)  | NOT NULL

```

## 9. Flask Routes Overview
### Purpose
Handles user interaction, rendering templates, and interacting with repositories.
### Key Routes
| Route            | Method | Purpose                                 |
|-----------------|--------|----------------------------------------- |
| /               | GET    | Homepage, lists all properties           |
| /property/<id>  | GET    | Displays a single property page          |
| /mybookings     | GET    | Shows logged-in user’s bookings          |
| /booking/create | POST   | Creates a new booking                    |
| /signup         | GET    | Shows signup form                        |
| /signup         | POST   | Creates a new user                       |
| /login          | GET    | Shows login page                         |
| /login          | POST   | Authenticates a user                     |
| /logout         | GET    | Logs out a user and clears session       |

### Example: Creating a Booking
```python
@app.route('/booking/create', methods=['POST'])
def create_booking():
    # Validate dates, convert inputs, calculate total_price, call BookingRepo
    ...
```
### Example: User Signup/Login
```python
@app.route('/signup', methods=['POST'])
def create_user():
    ...
@app.route('/login', methods=['POST'])
def login():
    ...

```


## 10. How Repositories Work Together
### Example flow:
1) User logs in → UserRepository.find_user_for_login
2) User views properties → PropertyRepo.all()
3) User clicks a property → PropertyRepo.get_by_property_id
4) User books property → BookingRepo.create(...)
5) Property gets marked as booked → PropertyRepo.mark_as_booked

## 11. Equality and Testing Notes
### Users
__eq__ ignores:
- created_at
- is_logged

This avoids flaky tests due to timestamps.

### Property & Booking
__eq__ uses:
```
return self.__dict__ == other.__dict__
```
Be careful:

- If DB adds timestamps or extra fields, tests may fail.


#
# Summary

This system uses:

- Models to represent database rows
- Repositories to interact with the database
- SHA-256 hashing for user passwords
- Joins to attach photos to properties
- Automatic timestamps via Python defaults or SQL
- It is clean, simple, and follows standard repository-pattern structure.





