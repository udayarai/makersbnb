import os
from flask import Flask, request, render_template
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


# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))
