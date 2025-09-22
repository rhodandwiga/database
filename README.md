# Library Management — FastAPI + MySQL

## Deliverables
- `database_schema.sql` — SQL schema (CREATE DATABASE, CREATE TABLEs, constraints, sample data)
- FastAPI app in `app/` with CRUD endpoints for Members, Books, and Loans
- `.env.example` and `requirements.txt`

## Requirements
- Python 3.10+
- XAMPP (or MySQL server) OR use sqlite by changing DATABASE_URL
- pip

## Setup (XAMPP)
1. Start MySQL from XAMPP Control Panel.
2. Import `database_schema.sql` in phpMyAdmin: http://localhost/phpmyadmin (Import → choose `database_schema.sql`, Go).
   This creates `library_db` and sample data.

## Setup (project)
1. Create virtualenv and activate (PowerShell):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
