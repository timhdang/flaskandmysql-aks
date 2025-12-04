CREATE DATABASE IF NOT EXISTS my_database;

USE my_database;

CREATE TABLE IF NOT EXISTS counter_db (
    id INT AUTO_INCREMENT PRIMARY KEY,
    value INT NOT NULL
);

-- Insert initial data into the counter_db table
INSERT INTO counter_db (value) VALUES (0);
