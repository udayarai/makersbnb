DROP TABLE IF EXISTS Bookings;
DROP SEQUENCE IF EXISTS Bookings_id_seq;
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
    created_at TIMESTAMP DEFAULT NOW(), 
    is_logged BOOLEAN
);
-- PROPERTY TABLE
CREATE SEQUENCE IF NOT EXISTS Properties_id_seq;
CREATE TABLE Properties (
    property_id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL,
    title VARCHAR(255),
    description VARCHAR(255),
    price DOUBLE PRECISION,
    address VARCHAR(255),
    city VARCHAR(255),
    votes INTEGER DEFAULT 0,
    property_type TEXT,
    no_rooms INTEGER,
    is_booked BOOLEAN DEFAULT FALSE,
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
    url VARCHAR(255) NOT NULL,
    CONSTRAINT fk_property
        FOREIGN KEY (property_id)
        REFERENCES Properties(property_id)
        ON DELETE CASCADE
);

-- BOOKING TABLE
CREATE SEQUENCE IF NOT EXISTS Bookings_id_seq;
CREATE TABLE Bookings (
    booking_id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL,
    property_id INTEGER NOT NULL,
    booking_start_date DATE NOT NULL,
    booking_end_date DATE NOT NULL,
    total_price DOUBLE PRECISION,
    num_of_nights INTEGER,
    created_at TIMESTAMP DEFAULT NOW(),
    CONSTRAINT fk_property
        FOREIGN KEY (property_id)
        REFERENCES Properties(property_id)
        ON DELETE CASCADE,
    CONSTRAINT fk_user
        FOREIGN KEY (user_id)
        REFERENCES Users(user_id)
        ON DELETE CASCADE
);


INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number, is_logged) VALUES ('Dom', 'Nowak', 'domino@gmail.com', 'dom123', 'password123', '071234674', FALSE);
INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number, is_logged) VALUES ('Alice', 'Kowalski', 'alicek@gmail.com', 'alicek12', 'mypassword1', '072345678', FALSE);
INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number, is_logged) VALUES ('Ben', 'Smith', 'bensmith@yahoo.com', 'bennyS', 'securepass22', '073456789', FALSE);
INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number, is_logged) VALUES ('Clara', 'Zielinski', 'claraz@gmail.com', 'cziel', 'pass4321', '074567890', FALSE);
INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number, is_logged) VALUES ('David', 'Lee', 'davidl@hotmail.com', 'dlee90', 'qwerty987', '075678901', FALSE);
INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number, is_logged) VALUES ('Ella', 'Nowicka', 'ellanowicka@gmail.com', 'ellaN', 'helloWorld55', '076789012', FALSE);
INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number, is_logged) VALUES ('Felix', 'Brown', 'felixb@outlook.com', 'fbrown', 'testpass66', '077890123', FALSE);
INSERT INTO Users (first_name, last_name, email, username, password_hash, phone_number, is_logged) VALUES ('Udaya', 'Rai', 'udayarai@hello.com', 'udayarai', '0e977053f316e4763a2f7db95510208f1a8e4300b38abcd256cfdcc90f65331a', '123985976', FALSE);


INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (2, 'Modern Apartment', 'Stylish apartment in the city center with great skyline views.', 200.0, '45 High Street', 'London', 120, 'Apartment', 2, FALSE);
INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (2, 'Seaside Villa', 'Luxury villa overlooking the sea with private pool and terrace.', 350.0, '8 Ocean Drive', 'London', 85, 'Villa', 5, FALSE);
INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (4, 'Mountain Cabin', 'Rustic wooden cabin with fireplace and hiking trails nearby.', 90.0, '22 Pinewood Trail', 'London', 67, 'Cabin', 2, FALSE);
INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (2, 'Downtown Loft', 'Open-plan loft with industrial design and modern amenities.', 180.0, '10 Brick Lane', 'Manchester', 134, 'Loft', 1, FALSE);
INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (1, 'Country Farmhouse', 'Spacious farmhouse surrounded by fields and fresh air.', 140.0, '5 Meadow Road', 'Manchester', 52, 'Farmhouse', 4, FALSE);
INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (4, 'Studio Flat', 'Compact studio perfect for solo travelers or students.', 75.0, '99 King Street', 'Manchester', 23, 'Studio', 1, FALSE);
INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (3, 'Luxury Penthouse', 'Top-floor penthouse with panoramic city views and private balcony.', 500.0, '120 Skyline Tower', 'London', 210, 'Penthouse', 3, FALSE);
INSERT INTO Properties (user_id, title, description, price, address, city, votes, property_type, no_rooms, is_booked) VALUES (4, 'Riverside Bungalow', 'Peaceful bungalow beside the river, ideal for relaxing weekends.', 160.0, '3 Willow Bank', 'London', 39, 'Bungalow', 2, FALSE);


INSERT INTO Photos (property_id, url) VALUES (1, 'https://images.pexels.com/photos/106399/pexels-photo-106399.jpeg');
INSERT INTO Photos (property_id, url) VALUES (1, 'https://images.pexels.com/photos/186077/pexels-photo-186077.jpeg');
INSERT INTO Photos (property_id, url) VALUES (2, 'https://images.pexels.com/photos/280229/pexels-photo-280229.jpeg');
INSERT INTO Photos (property_id, url) VALUES (2, 'https://images.pexels.com/photos/2635038/pexels-photo-2635038.jpeg');
INSERT INTO Photos (property_id, url) VALUES (3, 'https://images.pexels.com/photos/206172/pexels-photo-206172.jpeg');
INSERT INTO Photos (property_id, url) VALUES (3, 'https://images.pexels.com/photos/2724749/pexels-photo-2724749.jpeg');
INSERT INTO Photos (property_id, url) VALUES (4, 'https://images.pexels.com/photos/323775/pexels-photo-323775.jpeg');
INSERT INTO Photos (property_id, url) VALUES (4, 'https://images.pexels.com/photos/323772/pexels-photo-323772.jpeg');
INSERT INTO Photos (property_id, url) VALUES (5, 'https://images.pexels.com/photos/1457842/pexels-photo-1457842.jpeg');
INSERT INTO Photos (property_id, url) VALUES (5, 'https://images.pexels.com/photos/3315286/pexels-photo-3315286.jpeg');
INSERT INTO Photos (property_id, url) VALUES (6, 'https://images.pexels.com/photos/3615182/pexels-photo-3615182.jpeg');
INSERT INTO Photos (property_id, url) VALUES (6, 'https://images.pexels.com/photos/5472597/pexels-photo-5472597.jpeg');
INSERT INTO Photos (property_id, url) VALUES (7, 'https://images.pexels.com/photos/6758776/pexels-photo-6758776.jpeg');
INSERT INTO Photos (property_id, url) VALUES (7, 'https://images.pexels.com/photos/3288104/pexels-photo-3288104.png');
INSERT INTO Photos (property_id, url) VALUES (8, 'https://images.pexels.com/photos/2416933/pexels-photo-2416933.jpeg');
INSERT INTO Photos (property_id, url) VALUES (8, 'https://images.pexels.com/photos/6782437/pexels-photo-6782437.jpeg');


INSERT INTO Bookings (user_id, property_id, booking_start_date, booking_end_date, total_price, num_of_nights)
VALUES 
(1, 2, '2025-12-01', '2025-12-05', 800.00, 4),
(1, 3, '2026-01-10', '2026-01-15', 1250.00, 5);