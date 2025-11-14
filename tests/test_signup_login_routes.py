from playwright.sync_api import Page, expect

"""
When we create a new user
We see it in the users index
"""
def test_create_user(db_connection, page, test_web_address):
    db_connection.seed("seeds/web_data.sql")
    page.goto(f"http://{test_web_address}/newuser")

    page.fill("input[name='first_name']", "TestFirstName")
    page.fill("input[name='last_name']", "TestLastName")
    page.fill("input[name='email']", "TestEmail@test.com")
    page.fill("input[name='username']", "TestUsername")
    page.fill("input[name='password_hash']", "TestPassword123")
    page.fill("input[name='phone_number']", "12345678")

    page.get_by_role("button", name="Sign Up").click()
    page.wait_for_url(f"http://{test_web_address}/")

    list_items = page.locator("h2")
    expect(list_items).to_have_text([
        "Most Popular",
        "Popular homes in London",
        "Popular homes in Manchester"
    ])

def test_login_user(db_connection, page, test_web_address):
    db_connection.seed("seeds/web_data.sql")
    page.goto(f"http://{test_web_address}/loginpage")

    page.fill("input[name='username']", "udayarai")
    page.fill("input[name='password']", "udayarai123")

    page.get_by_role("button", name="Login").click()
    page.wait_for_url(f"http://{test_web_address}/")

    list_items = page.locator("h2")
    expect(list_items).to_have_text([
        "Most Popular",
        "Popular homes in London",
        "Popular homes in Manchester"
    ])
