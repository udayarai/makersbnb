DROP TABLE IF EXISTS Photos;
DROP SEQUENCE IF EXISTS Photos_id_seq;
DROP TABLE IF EXISTS Properties;
DROP SEQUENCE IF EXISTS Properties_id_seq;
DROP TABLE IF EXISTS Users;
DROP SEQUENCE IF EXISTS Users_id_seq;

-- USER TABLE
CREATE SEQUENCE IF NOT EXISTS Users_id_seq;
CREATE TABLE Users (
    user_id SERIAL PRIMARY KEY,
    first_name VARCHAR(255),
    last_name VARCHAR(255),
    email VARCHAR(255) UNIQUE,
    username VARCHAR (255) UNIQUE,
    password_hash VARCHAR(255),
    phone_number VARCHAR(20),
    created_at TIMESTAMP DEFAULT NOW()
);
-- PROPERTY TABLE
CREATE SEQUENCE IF NOT EXISTS Properties_id_seq;
CREATE TABLE Properties (
    property_id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL,
    title VARCHAR(255),
    description VARCHAR(255),
    -- photos (foreign key????),
    price FLOAT,
    address VARCHAR(255),
    city VARCHAR(255),
    votes INTEGER DEFAULT 0,
    property_type TEXT,
    no_rooms INTEGER,
    is_booked BOOLEAN,
    created_at TIMESTAMP DEFAULT NOW(),
    CONSTRAINT fk_user
        FOREIGN KEY (user_id)
        REFERENCES Users(user_id)
        ON DELETE CASCADE
);
-- PHOTO TABLE
CREATE SEQUENCE IF NOT EXISTS photos_id_seq;
CREATE TABLE Photos (
    photo_id SERIAL PRIMARY KEY,
    property_id INTEGER NOT NULL,
    url VARCHAR(255),
    CONSTRAINT fk_property
        FOREIGN KEY (property_id)
        REFERENCES Properties(property_id)
        ON DELETE CASCADE
);

INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number) VALUES ('Dom', 'Nowak', 'domino@gmail.com', 'dom123', 'password123', '071234674');
INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number) VALUES ('Alice', 'Kowalski', 'alicek@gmail.com', 'alicek12', 'mypassword1', '072345678');
INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number) VALUES ('Ben', 'Smith', 'bensmith@yahoo.com', 'bennyS', 'securepass22', '073456789');
INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number) VALUES ('Clara', 'Zielinski', 'claraz@gmail.com', 'cziel', 'pass4321', '074567890');
INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number) VALUES ('David', 'Lee', 'davidl@hotmail.com', 'dlee90', 'qwerty987', '075678901');
INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number) VALUES ('Ella', 'Nowicka', 'ellanowicka@gmail.com', 'ellaN', 'helloWorld55', '076789012');
INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number) VALUES ('Felix', 'Brown', 'felixb@outlook.com', 'fbrown', 'testpass66', '077890123');



INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (2, 'Modern Apartment', 'Stylish apartment in the city center with great skyline views.', 200.0, '45 High Street', 'London', 120, 'Apartment', 2, TRUE);

INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (2, 'Seaside Villa', 'Luxury villa overlooking the sea with private pool and terrace.', 350.0, '8 Ocean Drive', 'London', 85, 'Villa', 5, FALSE);

INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (4, 'Mountain Cabin', 'Rustic wooden cabin with fireplace and hiking trails nearby.', 90.0, '22 Pinewood Trail', 'London', 67, 'Cabin', 2, FALSE);

INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (2, 'Downtown Loft', 'Open-plan loft with industrial design and modern amenities.', 180.0, '10 Brick Lane', 'Manchester', 134, 'Loft', 1, TRUE);

INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (1, 'Country Farmhouse', 'Spacious farmhouse surrounded by fields and fresh air.', 140.0, '5 Meadow Road', 'Manchester', 52, 'Farmhouse', 4, FALSE);

INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (4, 'Studio Flat', 'Compact studio perfect for solo travelers or students.', 75.0, '99 King Street', 'Manchester', 23, 'Studio', 1, FALSE);

INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (3, 'Luxury Penthouse', 'Top-floor penthouse with panoramic city views and private balcony.', 500.0, '120 Skyline Tower', 'London', 210, 'Penthouse', 3, TRUE);

INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (4, 'Riverside Bungalow', 'Peaceful bungalow beside the river, ideal for relaxing weekends.', 160.0, '3 Willow Bank', 'London', 39, 'Bungalow', 2, FALSE);


