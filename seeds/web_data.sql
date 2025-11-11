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
    price INTEGER,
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
