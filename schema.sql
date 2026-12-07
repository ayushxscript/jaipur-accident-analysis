-- schema.sql
-- creates the database and the table for the accident project

-- step 1: create the database
CREATE DATABASE jaipur_accidents;

-- step 2: tell MySQL to use this database
USE jaipur_accidents;

-- step 3: create the table with one column for each field
CREATE TABLE accidents (
    accident_id INT PRIMARY KEY,   -- unique number for each accident
    accident_date DATE,            -- date of the accident
    hour INT,                      -- hour of the day (0 to 23)
    area VARCHAR(50),              -- area of Jaipur
    road_type VARCHAR(30),         -- main road, highway, lane, crossing
    weather VARCHAR(20),           -- clear, rain, fog, haze
    vehicle_type VARCHAR(20),      -- bike, car, auto, bus, truck
    severity VARCHAR(20),          -- minor, major, fatal
    injuries INT                   -- number of injured people
);