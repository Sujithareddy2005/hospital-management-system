# Hospital Management API

FastAPI + MySQL backend for managing doctors, patients, appointments, prescriptions, medicines, lab tests, and payments.

## Project structure

```text
hospital-management-project/
├── app.py                 # FastAPI app + uvicorn entrypoint
├── requirements.txt
├── README.md
├── config/
│   └── db_connection.py   # MySQL connection helper
├── router/                # API endpoints
├── controller/            # Business logic
└── repository/            # SQL queries
```

## Prerequisites

- Python 3.10+
- MySQL Server
- Database `hospital_db` with required tables already created

## Database configuration

Default connection values (same as before):

| Variable | Default |
|----------|---------|
| `DB_HOST` | `localhost` |
| `DB_USER` | `sujitha` |
| `DB_PASSWORD` | `sujitha10` |
| `DB_NAME` | `hospital_db` |

Override them with environment variables if needed (see OS-specific steps below).

---

## Setup on Linux

### 1. Install MySQL (if needed)

```bash
sudo apt update
sudo apt install mysql-server
sudo systemctl start mysql
```

Create the database and user if they do not exist yet, then create your tables.

### 2. Clone / open the project

```bash
cd hospital-management-project
```

### 3. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. (Optional) Set database environment variables

```bash
export DB_HOST=localhost
export DB_USER=sujitha
export DB_PASSWORD=sujitha10
export DB_NAME=hospital_db
```

### 6. Run the API

```bash
python app.py
```

Or:

```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

### 7. Open docs

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

---

## Setup on Windows

### 1. Install MySQL

Install MySQL Community Server from the official MySQL website, then create database `hospital_db` and the required tables.

### 2. Open the project in Command Prompt or PowerShell

```bat
cd hospital-management-project
```

### 3. Create and activate a virtual environment

Command Prompt:

```bat
python -m venv venv
venv\Scripts\activate.bat
```

PowerShell:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run once:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### 4. Install dependencies

```bat
pip install -r requirements.txt
```

### 5. (Optional) Set database environment variables

Command Prompt:

```bat
set DB_HOST=localhost
set DB_USER=sujitha
set DB_PASSWORD=sujitha10
set DB_NAME=hospital_db
```

PowerShell:

```powershell
$env:DB_HOST="localhost"
$env:DB_USER="sujitha"
$env:DB_PASSWORD="sujitha10"
$env:DB_NAME="hospital_db"
```

### 6. Run the API

```bat
python app.py
```

Or:

```bat
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

### 7. Open docs

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

---

## API modules

| Module | Base path |
|--------|-----------|
| Doctor | `/doctor` |
| Patient | `/patient` |
| Medicine | `/medicine` |
| Appointment | `/appointment` |
| Prescription | `/prescription` |
| Prescription Medicine | `/prescription_medicine` |
| Labtest | `/labtest` |
| Payment | `/payment` |

Each module supports create, list, get by id, update, and delete.
