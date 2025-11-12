from playwright.sync_api import Page, expect
from lib.property_repo import PropertyRepo
# # Tests for your routes go here

# """
# We can render the index page
# """
# def test_get_index(page, test_web_address):
#     # We load a virtual browser and navigate to the /index page
#     page.goto(f"http://{test_web_address}/index")

#     # We look at the <p> tag
#     p_tag = page.locator("p")

#     # We assert that it has the text "This is the homepage."
#     expect(p_tag).to_have_text("This is the homepage.")

"""
Get all properties
"""
def test_get_all_properties(db_connection):
    db_connection.seed('seeds/web_data.sql')
    repo = PropertyRepo(db_connection)

    properties = repo.all()

    assert len(properties) == 8  

    for prop in properties:
        assert len(prop.photo_urls) >= 1  
        assert all(url.startswith("http") for url in prop.photo_urls)

"""
Get a single property using ID
"""
def test_get_by_property_id(db_connection):
    db_connection.seed('seeds/web_data.sql')
    repo = PropertyRepo(db_connection)

    prop = repo.get_by_property_id(1)

    assert prop.property_id == 1
    assert prop.title == "Modern Apartment"
    assert prop.city == "London"
    assert len(prop.photo_urls) == 2
    assert all(url.startswith("http") for url in prop.photo_urls)

"""
Get properties by location
"""
def test_get_by_location(db_connection):
    db_connection.seed('seeds/web_data.sql')
    repo = PropertyRepo(db_connection)

    london_props = repo.get_by_location("London")

    assert all(prop.city == "London" for prop in london_props)
    assert len(london_props) > 0  

"""
Get all properties sorted by votes
"""
def test_get_all_by_popularity(db_connection):
    db_connection.seed('seeds/web_data.sql')
    repo = PropertyRepo(db_connection)

    popular_props = repo.all_from_most_popular_to_least()

    
    assert len(popular_props) == 8  


    votes = [p.votes for p in popular_props]
    assert votes == sorted(votes, reverse=True)

    
    assert popular_props[0].votes >= popular_props[-1].votes