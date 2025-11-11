from datetime import datetime
from lib.property import Property

"""
Property constructs with an property_id, user_id, username, title, description, photo_id, price, address, city, votes, property_type, no_rooms, is_booked, created_at
"""
def test_property_constructs():
    before = datetime.now()
    property = Property(1, 1, "testuser", "house 1", "hello world", 1, 85.50, "123 street", "London", 100, "apartment", 2, False)
    assert property.property_id == 1
    assert property.user_id == 1
    assert property.username == "testuser"
    assert property.title == "house 1"
    assert property.description == "hello world"
    assert property.photo_id == 1
    assert property.price == 85.50
    assert property.address == "123 street"
    assert property.city == "London"
    assert property.votes == 100
    assert property.property_type == "apartment"
    assert property.no_rooms == 2
    assert property.is_booked == False

    after = datetime.now()

    assert before <= property.created_at <= after #his checks that property.created_at falls between the two instants right before and after the object was created — perfect for non-deterministic datetime.now() behavior



"""
We can format users to strings nicely
"""
def test_property_format_nicely():
    property = Property(1, 1, "testuser", "house 1", "hello world", 1, 85.50, "123 street", "London", 100, "apartment", 2, False)
    assert str(property) == "Property(1, 1, testuser, house 1, hello world, 1, 85.50, 123 street, London, 100, apartment, 2, False)"
