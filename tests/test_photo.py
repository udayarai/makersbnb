from lib.photo import Photo
"""
Photo class constructs with photo_id, property_id and a url
"""
def test_photo_class_constructs():
    photo = Photo(1, 1, "http:/test/link")
    assert photo.id == 1
    assert photo.property_id == 1
    assert photo.url == "http:/test/link"

"""
Photo class formatting
"""
def test_photo_formatting():
    photo = Photo(1, 1, "http:/test/link")
    assert str(photo) == "Photo(1, 1, http:/test/link)"

"""
Photo class equality
"""
def test_if_photos_are_equal():
    photo_1 = Photo(1, 1, "http:/test/link")
    photo_2 = Photo(1, 1, "http:/test/link")
    assert photo_1 == photo_2