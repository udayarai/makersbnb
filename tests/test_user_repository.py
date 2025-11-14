from datetime import datetime
from lib.user_repository import UserRepository
from lib.user import User

"""
When we call UserRepository#all
We get a list of User objects reflecting the seed data.
"""
def test_get_all_users(db_connection): # See conftest.py to learn what `db_connection` is.
    db_connection.seed("seeds/web_data.sql") # Seed our database with some test data
    repository = UserRepository(db_connection) # Create a new UserRepository

    users = repository.get_all_users() # Get all books

    # Assert on the results
    assert users == [
        User(1, 'Dom', 'Nowak', 'domino@gmail.com', 'dom123', 'password123', '071234674', False),
        User(2, 'Alice', 'Kowalski', 'alicek@gmail.com', 'alicek12', 'mypassword1', '072345678' , False),
        User(3, 'Ben', 'Smith', 'bensmith@yahoo.com', 'bennyS', 'securepass22', '073456789' , False),
        User(4, 'Clara', 'Zielinski', 'claraz@gmail.com', 'cziel', 'pass4321', '074567890' , False),
        User(5, 'David', 'Lee', 'davidl@hotmail.com', 'dlee90', 'qwerty987', '075678901' , False),
        User(6, 'Ella', 'Nowicka', 'ellanowicka@gmail.com', 'ellaN', 'helloWorld55', '076789012' , False),
        User(7, 'Felix', 'Brown', 'felixb@outlook.com', 'fbrown', 'testpass66', '077890123' , False), 
        User(8, 'Udaya', 'Rai', 'udayarai@hello.com', 'udayarai', '0e977053f316e4763a2f7db95510208f1a8e4300b38abcd256cfdcc90f65331a', '123985976', False)
            ]
    

def test_get_single_user(db_connection):
    db_connection.seed("seeds/web_data.sql")
    repository = UserRepository(db_connection)

    user = repository.find(3)
    assert user == User(3, 'Ben', 'Smith', 'bensmith@yahoo.com', 'bennyS', 'securepass22', '073456789', False)

"""
When we call UserRepository#create
We get a new record in the database.
"""
def test_create_new_user(db_connection):
    db_connection.seed("seeds/web_data.sql")
    repository = UserRepository(db_connection)

    created_user = repository.create(User(None, 'testfirstname', 'testlastname', 'test@hotmail.co.uk', 'testuser', 'testpassword', '01234567'))
    assert created_user == User(9,'testfirstname', 'testlastname', 'test@hotmail.co.uk', 'testuser', 'testpassword', '01234567')

    result = repository.get_all_users()
    assert result == [
        User(1,'Dom', 'Nowak', 'domino@gmail.com', 'dom123', 'password123', '071234674', False),
        User(2,'Alice', 'Kowalski', 'alicek@gmail.com', 'alicek12', 'mypassword1', '072345678', False),
        User(3,'Ben', 'Smith', 'bensmith@yahoo.com', 'bennyS', 'securepass22', '073456789', False),
        User(4,'Clara', 'Zielinski', 'claraz@gmail.com', 'cziel', 'pass4321', '074567890', False),
        User(5,'David', 'Lee', 'davidl@hotmail.com', 'dlee90', 'qwerty987', '075678901', False),
        User(6,'Ella', 'Nowicka', 'ellanowicka@gmail.com', 'ellaN', 'helloWorld55', '076789012', False),
        User(7,'Felix', 'Brown', 'felixb@outlook.com', 'fbrown', 'testpass66', '077890123', False),
        User(8,'Udaya', 'Rai', 'udayarai@hello.com', 'udayarai', '0e977053f316e4763a2f7db95510208f1a8e4300b38abcd256cfdcc90f65331a', '123985976', False),
        User(9,'testfirstname', 'testlastname', 'test@hotmail.co.uk', 'testuser', '9f735e0df9a1ddc702bf0a1a7b83033f9f7153a00c29de82cedadc9957289b05', '01234567', False)
    ]

"""
User log in
"""
def test_log_in_user(db_connection):
    db_connection.seed("seeds/web_data.sql")
    repository = UserRepository(db_connection)
    result = repository.find_user_for_login("udayarai", "udayarai123").is_logged
    assert result == True


"""
User log out
"""
def test_log_in_user(db_connection):
    db_connection.seed("seeds/web_data.sql")
    repository = UserRepository(db_connection)
    result = repository.find_user_for_login("udayarai","udayarai123")
    logged_out = repository.logout(result.username).is_logged
    assert logged_out == False