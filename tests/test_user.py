from datetime import datetime
from lib.user import User

"""
User constructs with an user_id, first_name, last_name, email, username, password_hash, phone_number, created_at
"""
def test_user_constructs():
    before = datetime.now()
    user = User(1, "testfirstname", "testlastname", "test@hotmail.co.uk", "testuser", "testpassword", "01234567")
    assert user.user_id == 1
    assert user.first_name == "testfirstname"
    assert user.last_name == "testlastname"
    assert user.email == "test@hotmail.co.uk"
    assert user.username == "testuser"
    assert user.password_hash == "9f735e0df9a1ddc702bf0a1a7b83033f9f7153a00c29de82cedadc9957289b05"
    assert user.phone_number == "01234567"
    assert user.is_logged == False

    after = datetime.now()

    assert before <= user.created_at <= after #his checks that user.created_at falls between the two instants right before and after the object was created — perfect for non-deterministic datetime.now() behavior

"""
We can format users to strings nicely
"""
def test_users_format_nicely():
    user = User(1, "testfirstname", "testlastname", "test@hotmail.co.uk", "testuser", "testpassword", "01234567")
    assert str(user) == "User(1, testfirstname, testlastname, test@hotmail.co.uk, testuser, 9f735e0df9a1ddc702bf0a1a7b83033f9f7153a00c29de82cedadc9957289b05, 01234567)"

"""
We can compare two identical users
And have them be equal
"""
def test_users_are_equal():
    user1 = User(1, 'testfirstname', 'testlastname', 'test@hotmail.co.uk', 'testuser', 'testpassword', '01234567')
    user2 = User(1, 'testfirstname', 'testlastname', 'test@hotmail.co.uk', 'testuser', 'testpassword', '01234567')
    assert user1 == user2

"""
We can compare a string and a password hash
"""
def test_password_hash_equals_to_encoded_password():
    user = User(1, 'testfirstname', 'testlastname', 'test@hotmail.co.uk', 'testuser', 'testpassword', '01234567')
    assert user.password_hash == "9f735e0df9a1ddc702bf0a1a7b83033f9f7153a00c29de82cedadc9957289b05"

def test_password_hash_verification():
    user = User(1, 'testfirstname', 'testlastname', 'test@hotmail.co.uk', 'testuser', 'testpassword', '01234567')
    assert user.verify_password("testpassword") == True
    assert user.verify_password("wrongpassword") == False

