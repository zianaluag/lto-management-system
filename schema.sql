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

INSERT INTO driver(full_name, birthdate, sex, address, license_no, license_type, license_status, license_issued, license_expiry) VALUES
('Mary Grace Piattos', '1990-05-12', 'M', 'Quezon City', 'D01-90-001234', 'Professional', 'valid', '2020-05-12', '2025-05-12'),
('The Rock Dela Rosa', '1985-08-22', 'F', 'Manila', 'D02-85-005678', 'Non-Professional', 'valid', '2021-08-22', '2026-08-22'),
('Imee Mangga', '1995-03-10', 'M', 'Makati', 'D03-95-009876', 'Student', 'expired', '2019-03-10', '2024-03-10'),
('Tatay Diggy Karton', '1988-11-30', 'F', 'Pasig', 'D04-88-003456', 'Professional', 'suspended', '2018-11-30', '2023-11-30'),
('Binibining Baklang Harry', '1992-07-18', 'M', 'Cebu City', 'D05-92-007890', 'Non-Professional', 'valid', '2022-07-18', '2027-07-18');

INSERT INTO vehicle VALUES
('ABC1234', 'ENG001', 'CHS001', 'private', 'Toyota', 'Vios', 2018, 'White', 1),
('XYZ5678', 'ENG002', 'CHS002', 'motorcycle', 'Honda', 'Click', 2020, 'Red', 2),
('DEF9012', 'ENG003', 'CHS003', 'private', 'Mitsubishi', 'Mirage', 2019, 'Silver', 1),
('GHI3456', 'ENG004', 'CHS004', 'public', 'Toyota', 'Hiace', 2017, 'White', 3),
('JKL7890', 'ENG005', 'CHS005', 'motorcycle', 'Yamaha', 'Mio', 2021, 'Black', 5);