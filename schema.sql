CREATE DATABASE IF NOT EXISTS lto;

CREATE USER IF NOT EXISTS 'lto_admin'@'localhost' IDENTIFIED BY 'password123';
GRANT ALL PRIVILEGES ON lto.* TO 'lto_admin'@'localhost';
FLUSH PRIVILEGES;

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

INSERT INTO registration(plate_no, registration_date, expiry_date, status) VALUES
('ABC1234', '2024-01-15', '2025-01-15', 'expired'),
('ABC1234', '2025-01-20', '2026-01-20', 'active'),
('XYZ5678', '2024-06-10', '2025-06-10', 'expired'),
('DEF9012', '2025-03-05', '2026-03-05', 'active'),
('GHI3456', '2023-09-12', '2024-09-12', 'expired'),
('JKL7890', '2025-08-22', '2026-08-22', 'active');

INSERT INTO violation(driver_id, plate_no, violation_type, violation_date, location, city, fine_amount, officer, status) VALUES
(1, 'ABC1234', 'Overspeeding', '2025-02-14', 'EDSA', 'Quezon City', 1200.00, 'PO1 Cruz', 'paid'),
(2, 'XYZ5678', 'No Helmet', '2025-03-22', 'Roxas Blvd', 'Manila', 500.00, 'PO2 Garcia', 'unpaid'),
(1, 'DEF9012', 'Reckless Driving', '2025-04-10', 'C5 Road', 'Pasig', 2000.00, 'PO1 Cruz', 'contested'),
(3, 'GHI3456', 'Beating Red Light', '2025-01-05', 'Ayala Ave', 'Makati', 1000.00, 'PO3 Reyes', 'paid'),
(5, 'JKL7890', 'No Helmet', '2025-05-18', 'Mango Ave', 'Cebu City', 500.00, NULL, 'unpaid'),
(2, 'XYZ5678', 'Illegal Parking', '2025-06-01', 'Taft Ave', 'Manila', 300.00, 'PO2 Garcia', 'paid');