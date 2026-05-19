<p align="center">
  <img src="assets/app_icon.svg" width="140" alt="LTO IMS Logo">
</p>

<h1 align="center">LTO Information Management System</h1>

<p align="center">
  CMSC 127 Final Project
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Database-MariaDB-orange?logo=mariadb" alt="MariaDB">
  <img src="https://img.shields.io/badge/UI-CustomTkinter-1f6aa5" alt="CustomTkinter">
  <img src="https://img.shields.io/badge/Package_Manager-pip-green" alt="pip">
  <img src="https://img.shields.io/badge/Environment-venv-purple" alt="venv">
</p>

---

## Overview

The **LTO Information Management System** is a desktop application developed for CMSC 127.  
It simulates core Land Transportation Office operations such as:

- Driver management
- Vehicle management
- Vehicle registration tracking
- Traffic violation recording
- SQL-based reporting

The system uses **Python**, **CustomTkinter**, and **MariaDB/MySQL**.

---

## Packages Used

- `customtkinter`
- `pymysql`

Install dependencies using:

```bash
pip install -r requirements.txt
```

---

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/zianaluag/lto-management-system.git
cd lto-management-system

```

### 2. Create a virtual environment

#### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## Database Setup

Import the database schema:

```bash
mysql -u root -p < schema.sql
```

Update your database credentials in the project configuration if needed.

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

---

## Course Information

**CMSC 127 – File Processing and Database Systems**  
University of the Philippines Los Baños  
2nd Semester AY 2025–2026