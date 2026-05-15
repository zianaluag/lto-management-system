CREATE DATABASE IF NOT EXISTS lto;
USE lto;

CREATE TABLE driver(
    driver_id INT(4) AUTO_INCREMENT,
    full_name VARCHAR(50) NOT NULL,
    birthdate DATE,
    sex ENUM('M', 'F'),
    address VARCHAR(100),
    license_no VARCHAR(15),
    license_type ENUM('Student', 'Non-Professional', 'Professional'),
    license_status ENUM('valid', 'expired', 'suspended', 'revoked') DEFAULT 'valid',
    license_issued DATE,
    license_expiry DATE,
    CONSTRAINT driver_pk PRIMARY KEY(driver_id),
    CONSTRAINT driver_license_uk UNIQUE(license_no)
);