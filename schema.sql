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

CREATE TABLE vehicle(
    plate_no VARCHAR(10),
    engine_no VARCHAR(20),
    chassis_no VARCHAR(20),
    vehicle_type ENUM('motorcycle', 'private', 'public'),
    make VARCHAR(20),
    model VARCHAR(20),
    year INT(4),
    color VARCHAR(15),
    owner_id INT(4),
    CONSTRAINT vehicle_pk PRIMARY KEY(plate_no),
    CONSTRAINT vehicle_engine_uk UNIQUE(engine_no),
    CONSTRAINT vehicle_chassis_uk UNIQUE(chassis_no),
    CONSTRAINT vehicle_owner_fk FOREIGN KEY(owner_id) REFERENCES driver(driver_id)
);

CREATE TABLE registration(
    registration_no INT(6) AUTO_INCREMENT,
    plate_no VARCHAR(10),
    registration_date DATE,
    expiry_date DATE,
    status ENUM('active', 'expired', 'suspended') DEFAULT 'active',
    CONSTRAINT registration_pk PRIMARY KEY(registration_no),
    CONSTRAINT registration_plate_fk FOREIGN KEY(plate_no) REFERENCES vehicle(plate_no)
);

CREATE TABLE violation(
    violation_id INT(6) AUTO_INCREMENT,
    driver_id INT(4),
    plate_no VARCHAR(10),
    violation_type VARCHAR(30),
    violation_date DATE,
    location VARCHAR(50),
    city VARCHAR(30),
    fine_amount DECIMAL(8,2),
    officer VARCHAR(50),
    status ENUM('unpaid', 'paid', 'contested') DEFAULT 'unpaid',
    CONSTRAINT violation_pk PRIMARY KEY(violation_id),
    CONSTRAINT violation_driver_fk FOREIGN KEY(driver_id) REFERENCES driver(driver_id),
    CONSTRAINT violation_plate_fk FOREIGN KEY(plate_no) REFERENCES vehicle(plate_no)
);