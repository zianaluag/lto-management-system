CREATE DATABASE IF NOT EXISTS lto;
USE lto;

CREATE TABLE driver(
    driver_id INT(4) AUTO_INCREMENT,
    full_name VARCHAR(50) NOT NULL,
    birthdate DATE,
    sex ENUM('M', 'F'),
    address VARCHAR(100),
    CONSTRAINT driver_pk PRIMARY KEY(driver_id)
);