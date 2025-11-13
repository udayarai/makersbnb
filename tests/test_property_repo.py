from lib.property import *
from lib.property_repo import *


"""Call to get all of the properties"""
def test_get_all_properties(db_connection):
    db_connection.seed('seeds/web_data.sql')
    repo = PropertyRepo(db_connection)
    properties = repo.all()

    # Helper to extract key fields (excluding created_at)
    def key_fields(prop):
        return (
            prop.property_id,
            prop.user_id,
            prop.title,
            prop.description,
            prop.price,
            prop.address,
            prop.city,
            prop.votes,
            prop.property_type,
            prop.no_rooms,
            prop.is_booked,
            getattr(prop, 'photo_urls', None)
        )

    expected_properties = [
        (1, 2, 'Modern Apartment',
        'Stylish apartment in the city center with great skyline views.',
        200.0, '45 High Street', 'London', 120, 'Apartment', 2, False,
        [
            'https://images.pexels.com/photos/106399/pexels-photo-106399.jpeg',
            'https://images.pexels.com/photos/186077/pexels-photo-186077.jpeg'
        ]),
        (2, 2, 'Seaside Villa',
        'Luxury villa overlooking the sea with private pool and terrace.',
        350.0, '8 Ocean Drive', 'London', 85, 'Villa', 5, False,
        [
            'https://images.pexels.com/photos/280229/pexels-photo-280229.jpeg',
            'https://images.pexels.com/photos/2635038/pexels-photo-2635038.jpeg'
        ]),
        (3, 4, 'Mountain Cabin',
        'Rustic wooden cabin with fireplace and hiking trails nearby.',
        90.0, '22 Pinewood Trail', 'London', 67, 'Cabin', 2, False,
        [
            'https://images.pexels.com/photos/206172/pexels-photo-206172.jpeg',
            'https://images.pexels.com/photos/2724749/pexels-photo-2724749.jpeg'
        ]),
        (4, 2, 'Downtown Loft',
        'Open-plan loft with industrial design and modern amenities.',
        180.0, '10 Brick Lane', 'Manchester', 134, 'Loft', 1, False,
        [
            'https://images.pexels.com/photos/323775/pexels-photo-323775.jpeg',
            'https://images.pexels.com/photos/323772/pexels-photo-323772.jpeg'
        ]),
        (5, 1, 'Country Farmhouse',
        'Spacious farmhouse surrounded by fields and fresh air.',
        140.0, '5 Meadow Road', 'Manchester', 52, 'Farmhouse', 4, False,
        [
            'https://images.pexels.com/photos/1457842/pexels-photo-1457842.jpeg',
            'https://images.pexels.com/photos/3315286/pexels-photo-3315286.jpeg'
        ]),
        (6, 4, 'Studio Flat',
        'Compact studio perfect for solo travelers or students.',
        75.0, '99 King Street', 'Manchester', 23, 'Studio', 1, False,
        [
            'https://images.pexels.com/photos/3615182/pexels-photo-3615182.jpeg',
            'https://images.pexels.com/photos/5472597/pexels-photo-5472597.jpeg'
        ]),
        (7, 3, 'Luxury Penthouse',
        'Top-floor penthouse with panoramic city views and private balcony.',
        500.0, '120 Skyline Tower', 'London', 210, 'Penthouse', 3, False,
        [
            'https://images.pexels.com/photos/6758776/pexels-photo-6758776.jpeg',
            'https://images.pexels.com/photos/3288104/pexels-photo-3288104.png'
        ]),
        (8, 4, 'Riverside Bungalow',
        'Peaceful bungalow beside the river, ideal for relaxing weekends.',
        160.0, '3 Willow Bank', 'London', 39, 'Bungalow', 2, False,
        [
            'https://images.pexels.com/photos/2416933/pexels-photo-2416933.jpeg',
            'https://images.pexels.com/photos/6782437/pexels-photo-6782437.jpeg'
        ]),
    ]

    # Comparing all properties by key fields
    assert [key_fields(p) for p in properties] == expected_properties
"""
testing to get property by ID
"""
def test_get_by_property_id(db_connection):
    
    db_connection.seed('seeds/web_data.sql')
    
    repo = PropertyRepo(db_connection)
    
    
    property_id = 1
    
    
    prop = repo.get_by_property_id(property_id)
    
    # Checking the main fields
    assert prop.property_id == 1
    assert prop.user_id == 2
    assert prop.title == 'Modern Apartment'
    assert prop.description == 'Stylish apartment in the city center with great skyline views.'
    assert prop.price == 200.0
    assert prop.address == '45 High Street'
    assert prop.city == 'London'
    assert prop.votes == 120
    assert prop.property_type == 'Apartment'
    assert prop.no_rooms == 2
    assert prop.is_booked is False
    
    # Checking all photo URLs are present
    expected_urls = [
        'https://images.pexels.com/photos/106399/pexels-photo-106399.jpeg',
        'https://images.pexels.com/photos/186077/pexels-photo-186077.jpeg'
    ]
    assert prop.photo_urls == expected_urls
"""
testing to get property by location
"""
def test_get_by_location(db_connection):
    
    db_connection.seed('seeds/web_data.sql')

    
    repo = PropertyRepo(db_connection)

    
    test_city = 'London'

    
    properties = repo.get_by_location(test_city)

    
    assert isinstance(properties, list)
    assert len(properties) > 0  # there should be at least one property in London

    # Checking that each property returned is in the correct city
    for prop in properties:
        assert prop.city == test_city
        # Also checking photo_urls is a list
        assert isinstance(prop.photo_urls, list)
"""
testing to get all properties by votes ranking
"""
def test_all_by_popularity(db_connection):
    
    db_connection.seed('seeds/web_data.sql')

    
    repo = PropertyRepo(db_connection)

    
    properties = repo.all_from_most_popular_to_least()

    
    assert isinstance(properties, list)
    assert len(properties) > 0  # should return at least one property

    # Ensuring properties are sorted by votes descending
    votes = [prop.votes for prop in properties]
    assert votes == sorted(votes, reverse=True)

    # Ensure each property has a photo_urls list
    for prop in properties:
        assert isinstance(prop.photo_urls, list)
"""
test that a property is booked
"""
def test_mark_as_booked(db_connection):
    db_connection.seed('seeds/web_data.sql')

    
    repo = PropertyRepo(db_connection)

    
    property_id = 1

    #Ensuring it starts as not booked
    prop_before = repo.get_by_property_id(property_id)
    assert prop_before.is_booked == False

    # Marking as booked
    repo.mark_as_booked(property_id, True)

    # Fetching again to check if it updated
    prop_after = repo.get_by_property_id(property_id)
    assert prop_after.is_booked == True
