DROP DATABASE IF EXISTS lto;

CREATE DATABASE IF NOT EXISTS lto;

CREATE USER IF NOT EXISTS 'lto_admin'@'localhost' IDENTIFIED BY 'password123';
GRANT ALL PRIVILEGES ON lto.* TO 'lto_admin'@'localhost';
FLUSH PRIVILEGES;

USE lto;

CREATE TABLE driver(
    driver_id INT(4) AUTO_INCREMENT,
    full_name VARCHAR(50) NOT NULL,
    birthdate DATE NOT NULL,
    sex ENUM('M', 'F'),
    address VARCHAR(100) NOT NULL,
    license_no VARCHAR(15),
    license_type ENUM('Student', 'Non-Professional', 'Professional'),
    license_status ENUM('valid', 'expired', 'suspended', 'revoked') DEFAULT 'valid',
    license_issued DATE NOT NULL,
    license_expiry DATE NOT NULL,
    CONSTRAINT driver_pk PRIMARY KEY(driver_id),
    CONSTRAINT driver_license_uk UNIQUE(license_no)
);

CREATE TABLE vehicle(
    plate_no VARCHAR(10),
    engine_no VARCHAR(20),
    chassis_no VARCHAR(20),
    vehicle_type ENUM('A', 'A1', 'B', 'B1', 'B2', 'C', 'D', 'BE', 'CE'),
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
('Imee Mangga', '1995-03-10', 'M', 'Makati City', 'D03-95-009876', 'Student', 'expired', '2019-03-10', '2024-03-10'),
('Tatay Diggy Karton', '1988-11-30', 'F', 'Pasig City', 'D04-88-003456', 'Professional', 'suspended', '2018-11-30', '2023-11-30'),
('Binibining Baklang Harry', '1992-07-18', 'M', 'Cebu City', 'D05-92-007890', 'Non-Professional', 'valid', '2022-07-18', '2027-07-18'),

('Ian Maluag', '1991-02-14', 'M', 'Quezon City', 'D06-91-001245', 'Professional', 'valid', '2021-02-14', '2026-02-14'), 
('Mark Feliz Navidad', '1993-09-11', 'M', 'Taguig City', 'D07-93-008912', 'Student', 'expired', '2018-09-11', '2023-09-11'), 
('Shane Anobayan', '1987-06-23', 'F', 'Manila ', 'D08-87-004567', 'Non-Professional', 'valid', '2020-06-23', '2025-06-23'), 
('Van Arellano', '1995-04-19', 'M', 'Taguig City', 'D09-95-006789', 'Non-Professional', 'valid', '2022-04-19', '2027-04-19'), 
('Juan Cristo Bawagan', '1994-01-27', 'M', 'Parañaque City', 'D10-94-007654', 'Student', 'expired', '2017-01-27', '2022-01-27'), 

('Sara G. Duterte', '1989-08-09', 'F', 'Caloocan City', 'D11-89-005432', 'Professional', 'valid', '2021-08-09', '2026-08-09'), 
('Bungbung Marcus', '1992-10-15', 'M', 'Pasay City', 'D12-92-009111', 'Non-Professional', 'valid', '2020-10-15', '2025-10-15'), 
('Alan Peter Kawatano', '1986-03-03', 'M', 'Las Piñas City', 'D13-86-003210', 'Professional', 'valid', '2019-03-03', '2024-03-03'), 
('Loren Recto', '1997-07-22', 'M', 'Muntinlupa City', 'D14-97-004876', 'Student', 'valid', '2023-07-22', '2028-07-22'), 
('Robina Padilla', '1990-12-01', 'F', 'Makati City', 'D15-90-002341', 'Professional', 'suspended', '2019-12-01', '2024-12-01'), 

('Jiggy Estrada', '1991-11-08', 'M', 'Antipolo City', 'D16-91-001998', 'Professional', 'suspended', '2018-11-08', '2023-11-08'),
('Jewel Villanueva', '1993-05-17', 'F', 'Marikina City', 'D17-93-008321', 'Non-Professional', 'valid', '2022-05-17', '2027-05-17'),
('Francis Cheez', '1988-02-20', 'M', 'Valenzuela City', 'D18-88-007432', 'Professional', 'expired', '2016-02-20', '2021-02-20'),
('Camille Villain', '1996-09-29', 'F', 'Cavite City', 'D19-96-002567', 'Student', 'valid', '2021-09-29', '2026-09-29'),
('TVJ Sotto', '1985-12-13', 'M', 'Baguio', 'D20-85-005643', 'Professional', 'valid', '2020-12-13', '2025-12-13'),

('Bobbie Salazar', '1994-06-06', 'F', 'Iloilo City', 'D21-94-009765', 'Non-Professional', 'valid', '2023-06-06', '2028-06-06'), 
('Tristan Harris', '1990-01-18', 'M', 'Davao City', 'D22-90-001357', 'Professional', 'suspended', '2019-01-18', '2024-01-18'),
('Ina Montecillo', '1998-03-24', 'F', 'Cebu City', 'D23-98-008741', 'Student', 'valid', '2022-03-24', '2027-03-24'), 
('Honey Boy', '1987-07-30', 'M', 'Bacolod', 'D24-87-006852', 'Professional', 'expired', '2017-07-30', '2022-07-30'), 
('Jeffrey Sta. Maria', '1995-10-05', 'F', 'Tagaytay', 'D25-95-003468', 'Non-Professional', 'valid', '2021-10-05', '2026-10-05'),

('Luffy D. Batumbakal' , '1992-04-16', 'M', 'San Juan', 'D26-92-007159', 'Professional', 'valid', '2020-04-16', '2025-04-16'), 
('Nami Swan', '1991-08-28', 'F', 'Mandaluyong', 'D27-91-005753', 'Student', 'valid', '2023-08-28', '2028-08-28'), 
('Sanji Uzumaki', '1989-11-19', 'M', 'General Santos', 'D28-89-004269', 'Professional', 'suspended', '2018-11-19', '2023-11-19'), 
('Vivi Nerfed', '1997-02-07', 'F', 'Naga', 'D29-97-009864', 'Non-Professional', 'valid', '2022-02-07', '2027-02-07'), 
('Zoro Palaboy', '1986-06-14', 'M', 'Batangas', 'D30-86-002753', 'Professional', 'expired', '2016-06-14', '2021-06-14'), 

('JP Rizal', '1993-12-25', 'M', 'Laguna', 'D31-93-007951', 'Student', 'valid', '2021-12-25', '2026-12-25'),  
('Ferdinand Blumentritt', '1990-09-09', 'M', 'Cagayan de Oro', 'D32-90-005147', 'Professional', 'valid', '2020-09-09', '2025-09-09'), 
('Josephine Bracken','1998-05-21', 'F', 'Zamboanga', 'D33-98-003951', 'Non-Professional', 'valid', '2023-05-21', '2028-05-21'), 
('Maximo Viola', '1985-01-31', 'M', 'Dagupan', 'D34-85-001468', 'Professional', 'suspended', '2019-01-31', '2024-01-31'), 
('Segunda Katigbak', '1996-07-12', 'F', 'Puerto Princesa', 'D35-96-009357', 'Student', 'expired', '2018-07-12', '2023-07-12'), 

('Coco Melon Martin', '1992-10-03', 'M', 'Olongapo City', 'D36-92-007246', 'Professional', 'valid', '2022-10-03', '2027-10-03'), 
('Kathyrn St. Bernard', '1994-03-18', 'F', 'Tarlac', 'D37-94-006741', 'Non-Professional', 'valid', '2021-03-18', '2026-03-18'), 
('Daniel Pamilya', '1988-08-26', 'M', 'Legazpi', 'D38-88-005852', 'Professional', 'expired', '2017-08-26', '2022-08-26'), 
('Bavarian Rivera', '1997-11-14', 'F', 'Laguna', 'D39-97-004123', 'Student', 'valid', '2023-11-14', '2028-11-14'), 
('James Read', '1991-04-08', 'M', 'Tacloban', 'D40-91-002864', 'Professional', 'valid', '2020-04-08', '2025-04-08'),


('Eren Yeyger', '1995-06-29', 'M', 'Lipa City', 'D41-95-008642', 'Non-Professional', 'suspended', '2019-06-29', '2024-06-29'), 
('Reiner Brownout', '1987-09-17', 'M', 'Butuan', 'D42-87-001753', 'Professional', 'valid', '2021-09-17', '2026-09-17'), 
('Annie Lechonhart', '1993-01-05', 'F', 'Cebu City', 'D43-93-003951', 'Student', 'expired', '2018-01-05', '2023-01-05'), 
('Berting Hover', '1989-12-20', 'M', 'Cotabato', 'D44-89-006357', 'Professional', 'valid', '2022-12-20', '2027-12-20'), 
('Hanger Zoe', '1998-02-11', 'F', 'Surigao', 'D45-98-007468', 'Non-Professional', 'valid', '2023-02-11', '2028-02-11'),

('Becky Pamintuan', '1991-03-27', 'F', 'Navotas', 'D46-91-004215', 'Professional', 'valid', '2021-03-27', '2026-03-27'), 
('Albert Macapagal', '1996-08-14', 'M', 'Malabon', 'D47-96-008764', 'Non-Professional', 'valid', '2022-08-14', '2027-08-14'), 
('Mike Escudero', '1988-12-05', 'M', 'Angeles City', 'D48-88-001953', 'Professional', 'suspended', '2019-12-05', '2024-12-05'), 
('Aristotle Ramos', '1994-06-30', 'M', 'Biñan', 'D49-94-006482', 'Student', 'expired', '2018-06-30', '2023-06-30'), 
('Mozart Aquino', '1999-10-21', 'M', 'Santa Rosa', 'D50-99-009731', 'Non-Professional', 'valid', '2023-10-21', '2028-10-21');


INSERT INTO vehicle VALUES
('ABC1234', 'ENG001', 'CHS001', 'B',  'Toyota',     'Vios',           2018, 'White',  1),
('XYZ5678', 'ENG002', 'CHS002', 'A',  'Honda',      'Click',          2020, 'Red',    2),
('DEF9012', 'ENG003', 'CHS003', 'B',  'Mitsubishi', 'Mirage',         2019, 'Silver', 1),
('GHI3456', 'ENG004', 'CHS004', 'B1', 'Toyota',     'Hiace',          2017, 'White',  3),
('JKL7890', 'ENG005', 'CHS005', 'A',  'Yamaha',     'Mio',            2021, 'Black',  5),

('MNO1122', 'ENG006', 'CHS006', 'B',  'Honda',      'City',           2022, 'Blue',   4),
('PQR3344', 'ENG007', 'CHS007', 'B1', 'Isuzu',      'Jeepney',        2015, 'Green',  6),
('STU5566', 'ENG008', 'CHS008', 'A',  'Suzuki',     'Raider',         2023, 'Black',  7),
('VWX7788', 'ENG009', 'CHS009', 'B',  'Nissan',     'Almera',         2019, 'Gray',   8),
('YZA9900', 'ENG010', 'CHS010', 'B',  'Ford',       'Everest',        2020, 'White',  9),

('BCD1111', 'ENG011', 'CHS011', 'D',  'Hyundai',    'County',         2016, 'Yellow', 10),
('EFG2222', 'ENG012', 'CHS012', 'A',  'Kawasaki',   'Barako',         2021, 'Red',    11),
('HIJ3333', 'ENG013', 'CHS013', 'B',  'Toyota',     'Fortuner',       2022, 'Black',  12),
('KLM4444', 'ENG014', 'CHS014', 'B',  'Mazda',      'CX5',            2021, 'Blue',   13),
('NOP5555', 'ENG015', 'CHS015', 'A',  'Honda',      'Wave',           2018, 'White',  14),

('QRS6666', 'ENG016', 'CHS016', 'D',  'Toyota',     'Coaster',        2014, 'Silver', 15),
('TUV7777', 'ENG017', 'CHS017', 'B',  'Chevrolet',  'Spark',          2017, 'Orange', 16),
('WXY8888', 'ENG018', 'CHS018', 'B',  'Kia',        'Soluto',         2023, 'Red',    17),
('ZAB9999', 'ENG019', 'CHS019', 'A',  'Yamaha',     'NMAX',           2022, 'Gray',   18),
('CDE1010', 'ENG020', 'CHS020', 'B1', 'Mitsubishi', 'L300',           2015, 'White',  19),

('FGH2020', 'ENG021', 'CHS021', 'B',  'Subaru',     'Forester',       2021, 'Green',  20),
('IJK3030', 'ENG022', 'CHS022', 'A',  'Suzuki',     'Skydrive',       2019, 'Blue',   21),
('LMN4040', 'ENG023', 'CHS023', 'B',  'Toyota',     'Corolla',        2018, 'Black',  22),
('OPQ5050', 'ENG024', 'CHS024', 'D',  'Hino',       'Bus',            2013, 'Yellow', 23),
('RST6060', 'ENG025', 'CHS025', 'A',  'Honda',      'Beat',           2020, 'Pink',   24),

('UVW7070', 'ENG026', 'CHS026', 'B',  'BMW',        'X3',             2022, 'White',  25),
('XYZ8080', 'ENG027', 'CHS027', 'B',  'Audi',       'A4',             2021, 'Silver', 26),
('AAA9090', 'ENG028', 'CHS028', 'A',  'KTM',        'Duke',           2023, 'Orange', 27),
('BBB1212', 'ENG029', 'CHS029', 'B1', 'Isuzu',      'Modern Jeepney', 2022, 'Blue',   28),
('CCC2323', 'ENG030', 'CHS030', 'B',  'Tesla',      'Model 3',        2024, 'White',  29),

('DDD3434', 'ENG031', 'CHS031', 'B',  'Hyundai',    'Tucson',         2020, 'Gray',   30),
('EEE4545', 'ENG032', 'CHS032', 'A',  'Yamaha',     'Aerox',          2021, 'Blue',   31),
('FFF5656', 'ENG033', 'CHS033', 'B1', 'Nissan',     'Urvan',          2016, 'White',  32),
('GGG6767', 'ENG034', 'CHS034', 'B',  'Honda',      'Civic',          2019, 'Black',  33),
('HHH7878', 'ENG035', 'CHS035', 'A',  'Suzuki',     'Smash',          2017, 'Red',    34),

('III8989', 'ENG036', 'CHS036', 'B2', 'Ford',       'Ranger',         2021, 'Blue',   35),
('JJJ9091', 'ENG037', 'CHS037', 'B1', 'Toyota',     'FX',             2012, 'Silver', 36),
('KKK1213', 'ENG038', 'CHS038', 'A',  'Honda',      'ADV160',         2024, 'Black',  37),
('LLL2324', 'ENG039', 'CHS039', 'B',  'Mitsubishi', 'Montero',        2023, 'White',  38),
('MMM3435', 'ENG040', 'CHS040', 'B',  'Geely',      'Coolray',        2022, 'Red',    39),

('NNN4546', 'ENG041', 'CHS041', 'A',  'Kawasaki',   'Rouser',         2020, 'Green',  40),
('OOO5657', 'ENG042', 'CHS042', 'B1', 'Hyundai',    'Starex',         2018, 'Black',  41),
('PPP6768', 'ENG043', 'CHS043', 'B',  'Toyota',     'Camry',          2021, 'Gray',   42),
('QQQ7879', 'ENG044', 'CHS044', 'A',  'Yamaha',     'Sniper',         2022, 'Blue',   43),
('RRR8980', 'ENG045', 'CHS045', 'B',  'Peugeot',    '3008',           2020, 'White',  44),

('SSS9092', 'ENG046', 'CHS046', 'C',  'Fuso',       'Canter',         2017, 'Yellow', 45),
('TTT1214', 'ENG047', 'CHS047', 'A',  'Honda',      'PCX',            2023, 'Silver', 46),
('UUU2325', 'ENG048', 'CHS048', 'B',  'Lexus',      'RX350',          2024, 'Black',  47),
('VVV3436', 'ENG049', 'CHS049', 'B',  'Suzuki',     'Ertiga',         2019, 'White',  48),
('WWW4547', 'ENG050', 'CHS050', 'A',  'Honda',      'TMX',            2018, 'Red',    49);


INSERT INTO registration(plate_no, registration_date, expiry_date, status) VALUES
('ABC1234', '2024-01-15', '2025-01-15', 'expired'),
('ABC1234', '2025-01-20', '2026-01-20', 'active'),
('XYZ5678', '2024-06-10', '2025-06-10', 'expired'),
('DEF9012', '2025-03-05', '2026-03-05', 'active'),
('GHI3456', '2023-09-12', '2024-09-12', 'expired'),

('JKL7890', '2025-08-22', '2026-08-22', 'active'),
('MNO1122', '2025-02-11', '2026-02-11', 'active'),
('PQR3344', '2023-11-01', '2024-11-01', 'expired'),
('STU5566', '2025-04-18', '2026-04-18', 'active'),
('VWX7788', '2024-07-20', '2025-07-20', 'expired'),

('YZA9900', '2025-01-09', '2026-01-09', 'active'),
('BCD1111', '2023-05-14', '2024-05-14', 'expired'),
('EFG2222', '2025-06-30', '2026-06-30', 'active'),
('HIJ3333', '2025-03-25', '2026-03-25', 'active'),
('KLM4444', '2024-09-10', '2025-09-10', 'active'),

('NOP5555', '2023-12-05', '2024-12-05', 'expired'),
('QRS6666', '2024-01-28', '2025-01-28', 'expired'),
('TUV7777', '2025-05-15', '2026-05-15', 'active'),
('WXY8888', '2025-02-17', '2026-02-17', 'active'),
('ZAB9999', '2024-10-22', '2025-10-22', 'active'),

('CDE1010', '2023-08-19', '2024-08-19', 'expired'),
('FGH2020', '2025-01-30', '2026-01-30', 'active'),
('IJK3030', '2024-06-12', '2025-06-12', 'expired'),
('LMN4040', '2025-03-08', '2026-03-08', 'active'),
('OPQ5050', '2023-07-27', '2024-07-27', 'expired'),

('RST6060', '2025-04-01', '2026-04-01', 'active'),
('UVW7070', '2025-02-13', '2026-02-13', 'active'),
('XYZ8080', '2024-11-05', '2025-11-05', 'active'),
('AAA9090', '2025-06-18', '2026-06-18', 'active'),
('BBB1212', '2024-01-21', '2025-01-21', 'expired'),

('CCC2323', '2025-07-09', '2026-07-09', 'active'),
('DDD3434', '2024-05-16', '2025-05-16', 'expired'),
('EEE4545', '2025-03-11', '2026-03-11', 'active'),
('FFF5656', '2023-10-30', '2024-10-30', 'expired'),
('GGG6767', '2025-01-26', '2026-01-26', 'active'),

('HHH7878', '2024-08-08', '2025-08-08', 'active'),
('III8989', '2025-02-20', '2026-02-20', 'active'),
('JJJ9091', '2023-09-14', '2024-09-14', 'expired'),
('KKK1213', '2025-05-28', '2026-05-28', 'active'),
('LLL2324', '2025-04-09', '2026-04-09', 'active'),

('MMM3435', '2024-12-01', '2025-12-01', 'active'),
('NNN4546', '2024-03-17', '2025-03-17', 'expired'),
('OOO5657', '2025-06-06', '2026-06-06', 'active'),
('PPP6768', '2025-01-04', '2026-01-04', 'active'),
('QQQ7879', '2024-07-29', '2025-07-29', 'expired'),

('RRR8980', '2025-03-19', '2026-03-19', 'active'),
('SSS9092', '2023-11-23', '2024-11-23', 'expired'),
('TTT1214', '2025-02-27', '2026-02-27', 'active'),
('UUU2325', '2025-05-10', '2026-05-10', 'active'),
('VVV3436', '2024-04-15', '2025-04-15', 'expired'),

('WWW4547', '2025-01-31', '2026-01-31', 'active');


INSERT INTO violation(driver_id, plate_no, violation_type, violation_date, location, city, fine_amount, officer, status) VALUES
(1, 'ABC1234', 'Overspeeding', '2025-02-14', 'EDSA', 'Quezon City', 1200.00, 'PO1 Cruz', 'paid'),
(2, 'XYZ5678', 'No Helmet', '2025-03-22', 'Roxas Blvd', 'Manila', 500.00, 'PO2 Garcia', 'unpaid'),
(1, 'DEF9012', 'Reckless Driving', '2025-04-10', 'C5 Road', 'Pasig', 2000.00, 'PO1 Cruz', 'contested'),
(3, 'GHI3456', 'Beating Red Light', '2025-01-05', 'Ayala Ave', 'Makati', 1000.00, 'PO3 Reyes', 'paid'),
(5, 'JKL7890', 'No Helmet', '2025-05-18', 'Mango Ave', 'Cebu City', 500.00, NULL, 'unpaid'),

(2, 'XYZ5678', 'Illegal Parking', '2025-06-01', 'Taft Ave', 'Manila', 300.00, 'PO2 Garcia', 'paid'),
(4, 'MNO1122', 'Overspeeding', '2025-02-25', 'Commonwealth Ave', 'Quezon City', 1500.00, 'PO1 Santos', 'paid'),
(6, 'PQR3344', 'Overloading', '2024-10-11', 'McArthur Highway', 'Bulacan', 2500.00, 'PO3 Reyes', 'unpaid'),
(7, 'STU5566', 'No Helmet', '2025-05-03', 'Session Road', 'Baguio', 500.00, 'PO2 Lim', 'paid'),
(8, 'VWX7788', 'Illegal Parking', '2025-01-20', 'Ortigas Ave', 'Pasig', 300.00, 'PO1 Cruz', 'paid'),

(9, 'YZA9900', 'Overspeeding', '2025-03-09', 'SLEX', 'Laguna', 1800.00, 'PO2 Garcia', 'unpaid'),
(10, 'BCD1111', 'Franchise Violation', '2024-04-18', 'España Blvd', 'Manila', 3000.00, 'PO3 Reyes', 'contested'),
(11, 'EFG2222', 'No Helmet', '2025-07-01', 'Aurora Blvd', 'Quezon City', 500.00, 'PO1 Santos', 'paid'),
(12, 'HIJ3333', 'Coding Violation', '2025-04-14', 'EDSA', 'Mandaluyong', 1000.00, 'PO2 Garcia', 'paid'),
(13, 'KLM4444', 'Overspeeding', '2025-02-28', 'NLEX', 'Pampanga', 2000.00, 'PO1 Cruz', 'unpaid'),

(14, 'NOP5555', 'No Helmet', '2024-09-30', 'Colon St', 'Cebu City', 500.00, NULL, 'paid'),
(15, 'QRS6666', 'Smoke Belching', '2024-11-12', 'JP Rizal', 'Makati', 1500.00, 'PO3 Reyes', 'unpaid'),
(16, 'TUV7777', 'Illegal Parking', '2025-06-02', 'Katipunan Ave', 'Quezon City', 300.00, 'PO2 Lim', 'paid'),
(17, 'WXY8888', 'Reckless Driving', '2025-03-21', 'C5 Road', 'Taguig', 2200.00, 'PO1 Santos', 'contested'),
(18, 'ZAB9999', 'No Helmet', '2025-01-30', 'Osmeña Blvd', 'Cebu City', 500.00, 'PO2 Garcia', 'paid'),

(19, 'CDE1010', 'Overloading', '2024-06-15', 'Quirino Highway', 'Quezon City', 2500.00, 'PO3 Reyes', 'unpaid'),
(20, 'FGH2020', 'Overspeeding', '2025-02-07', 'SCTEX', 'Tarlac', 1700.00, 'PO1 Cruz', 'paid'),
(21, 'IJK3030', 'No Helmet', '2025-04-25', 'Marcos Highway', 'Antipolo', 500.00, 'PO2 Lim', 'unpaid'),
(22, 'LMN4040', 'Coding Violation', '2025-05-06', 'EDSA', 'Pasay', 1000.00, 'PO1 Santos', 'paid'),
(23, 'OPQ5050', 'Franchise Violation', '2024-05-22', 'Ayala Ave', 'Makati', 3000.00, 'PO3 Reyes', 'contested'),

(24, 'RST6060', 'No Helmet', '2025-04-17', 'Rizal Ave', 'Manila', 500.00, NULL, 'paid'),
(25, 'UVW7070', 'Tint Violation', '2025-03-13', 'EDSA', 'Quezon City', 800.00, 'PO2 Garcia', 'paid'),
(26, 'XYZ8080', 'Illegal Parking', '2025-01-18', 'BGC', 'Taguig', 300.00, 'PO1 Cruz', 'paid'),
(27, 'AAA9090', 'No Helmet', '2025-07-10', 'Diversion Road', 'Iloilo', 500.00, 'PO2 Lim', 'unpaid'),
(28, 'BBB1212', 'Overloading', '2024-09-01', 'National Highway', 'Batangas', 2500.00, 'PO3 Reyes', 'paid'),

(29, 'CCC2323', 'Overspeeding', '2025-08-01', 'Skyway', 'Makati', 2200.00, 'PO1 Santos', 'unpaid'),
(30, 'DDD3434', 'Coding Violation', '2025-04-29', 'C5 Road', 'Pasig', 1000.00, 'PO2 Garcia', 'paid'),
(31, 'EEE4545', 'No Helmet', '2025-05-11', 'Lacson St', 'Bacolod', 500.00, NULL, 'paid'),
(32, 'FFF5656', 'Smoke Belching', '2024-08-20', 'EDSA', 'Quezon City', 1500.00, 'PO3 Reyes', 'unpaid'),
(33, 'GGG6767', 'Illegal Parking', '2025-02-15', 'Taft Ave', 'Manila', 300.00, 'PO1 Cruz', 'paid'),

(34, 'HHH7878', 'No Helmet', '2025-06-21', 'Magsaysay Ave', 'Davao City', 500.00, 'PO2 Lim', 'paid'),
(35, 'III8989', 'Overspeeding', '2025-03-27', 'NLEX', 'Bulacan', 1900.00, 'PO1 Santos', 'unpaid'),
(36, 'JJJ9091', 'Franchise Violation', '2024-07-14', 'Alabang Zapote Rd', 'Las Piñas', 3000.00, 'PO3 Reyes', 'contested'),
(37, 'KKK1213', 'No Helmet', '2025-06-04', 'Gov Forbes St', 'Manila', 500.00, 'PO2 Garcia', 'paid'),
(38, 'LLL2324', 'Tint Violation', '2025-04-22', 'Ortigas Ave', 'Pasig', 800.00, 'PO1 Cruz', 'paid'),

(39, 'MMM3435', 'Overspeeding', '2025-02-09', 'SLEX', 'Batangas', 2100.00, 'PO1 Santos', 'contested'),
(40, 'NNN4546', 'No Helmet', '2025-01-16', 'CM Recto', 'Davao City', 500.00, NULL, 'unpaid'),
(41, 'OOO5657', 'Illegal Parking', '2025-06-12', 'España Blvd', 'Manila', 300.00, 'PO2 Lim', 'paid'),
(42, 'PPP6768', 'Coding Violation', '2025-03-02', 'EDSA', 'Makati', 1000.00, 'PO1 Cruz', 'paid'),
(43, 'QQQ7879', 'No Helmet', '2025-05-19', 'Bonifacio St', 'Baguio', 500.00, 'PO2 Garcia', 'unpaid'),

(44, 'RRR8980', 'Overspeeding', '2025-04-05', 'Skyway', 'Parañaque', 1800.00, 'PO1 Santos', 'paid'),
(45, 'SSS9092', 'Smoke Belching', '2024-10-27', 'Commonwealth Ave', 'Quezon City', 1500.00, 'PO3 Reyes', 'unpaid'),
(46, 'TTT1214', 'No Helmet', '2025-03-15', 'Roxas Blvd', 'Pasay', 500.00, NULL, 'paid'),
(47, 'UUU2325', 'Illegal Parking', '2025-06-08', 'Ayala Center', 'Cebu City', 300.00, 'PO2 Lim', 'paid'),
(48, 'VVV3436', 'Coding Violation', '2025-02-01', 'EDSA', 'Quezon City', 1000.00, 'PO1 Cruz', 'unpaid'),

(49, 'WWW4547', 'No Helmet', '2025-04-30', 'National Highway', 'Laguna', 500.00, 'PO2 Garcia', 'paid');
