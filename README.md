<p align="center">
  <img src="assets/app_icon.svg" width="140" alt="LTO IMS Logo">
</p>

<h1 align="center">LTO Information Management System</h1>

<p align="center">
  A desktop app for managing drivers, vehicles, registrations, and traffic violations.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Database-MariaDB-orange?logo=mariadb" alt="MariaDB">
  <img src="https://img.shields.io/badge/UI-CustomTkinter-1f6aa5" alt="CustomTkinter">
  <img src="https://img.shields.io/badge/Driver-pymysql-green" alt="pymysql">
  <img src="https://img.shields.io/badge/Env-venv-purple" alt="venv">
</p>

---

## Overview

The **LTO Information Management System** is a desktop application built for CMSC 127.
It simulates a simplified version of Land Transportation Office operations, focusing on
proper database design, data integrity, and SQL-based reporting.

The app is built with **Python** and **CustomTkinter** for the interface, **pymysql** as the
database connector, and **MariaDB** as the relational database. The code follows a simple
Model–View–Controller (MVC) layout to keep the database logic, UI, and all of the data classes separate.

---

## Features

**Driver Management**
- Add, update, delete, and search driver records
- Tracks license number, type, status, and issuance/expiry dates

**Vehicle Management**
- Add, update, delete, and search vehicle records
- Each vehicle is linked to an owner (driver)

**Registration Management**
- Record registrations and renewals
- Keeps a per-vehicle registration history

**Violation Management**
- Record traffic violations per driver and per vehicle
- Tracks violation type, date, location, fine, officer, and status

**Reports (SQL-based)**
1. Registered drivers filtered by license type, status, age range, and sex
2. All vehicles owned by a given driver
3. Vehicles with expired registrations as of a given date
4. Drivers with expired or suspended licenses
5. Violations by a given driver within a date range
6. Total violations per violation type for a given year
7. Vehicles involved in violations within a given city or region

---

## Project Structure

```
lto-management-system/
├── main.py                 # entry point: sets up the DB and the window
├── sql_connector.py        # MariaDB wrapper class built on pymysql
├── schema.sql              # database schema + sample data
├── requirements.txt        # file where python dependencies are stored
├── assets/                 # app icons
├── models/                 # plain data classes (driver, vehicle, registration, violation)
├── controllers/            # SQL logic for each table (CRUD + queries)
└── views/                  # CustomTkinter UI (main window + one tab per feature)
```

---

## Database Schema

Four tables, defined in `schema.sql`:

| Table          | Key fields                                  | Links to            |
|----------------|---------------------------------------------|---------------------|
| `driver`       | `driver_id` (PK), `license_no` (unique)     | —                   |
| `vehicle`      | `plate_no` (PK), `owner_id`                 | `driver(driver_id)` |
| `registration` | `registration_no` (PK), `plate_no`          | `vehicle(plate_no)` |
| `violation`    | `violation_id` (PK), `driver_id`, `plate_no`| `driver`, `vehicle` |

A driver can own many vehicles, each vehicle can have many registrations, and violations
reference both the driver and the vehicle involved.

---

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/zianaluag/lto-management-system.git
cd lto-management-system
```

### 2. Create and activate a virtual environment

**Windows**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Database Setup

Run the schema file as the MariaDB root user. This drops and recreates the `lto` database,
creates the `lto_admin` user, and loads the sample data:

```bash
mysql -u root -p < schema.sql
```

The app connects using the credentials set in `main.py`:

```python
db = MariaDB(
    user="lto_admin",
    password="password123",
    database="lto",
)
```

These match the user created by `schema.sql`. If you change them, update both files.

---

## Running the Application

```bash
python main.py
```

---

## Sharkian Team Members

- Nicole **Sh**ane Abonal
- M**ark** Justin Feliciano
- Zander **Ian** Aluag
