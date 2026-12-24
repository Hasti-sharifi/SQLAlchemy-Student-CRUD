# HM SQLAlchemy - Student CRUD

A small Python project demonstrating basic database operations with **SQLAlchemy ORM** and **SQLite**. The project defines a `Student` model and shows how to create, read, update, and delete student records.

## Technologies

- Python
- SQLAlchemy ORM (`2.1.10` in the supplied environment)
- SQLite

## Project structure

```text
HM_sqlalchemy/
├── SRC/
│   └── app.py
├── School.db          # Local SQLite database (if retained)
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/<YOUR-USERNAME>/HM-SQLAlchemy-Student-CRUD.git
   cd HM-SQLAlchemy-Student-CRUD
   ```

2. Create and activate a virtual environment:

   **Windows (PowerShell):**
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run

Run the application from the repository root:

```bash
python SRC/app.py
```

The application connects to `School.db` using a relative SQLite path. If the database file does not exist, SQLite creates it, and SQLAlchemy creates the `Student` table.

## Student model

The `Student` table contains:

| Column | Type | Description |
|---|---|---|
| `id` | Integer | Primary key |
| `name` | String | Student name (required) |
| `score` | Float | Student score |

## CRUD examples

The source file includes examples for:

- **Create:** add one or more students with `db.add()` / `db.add_all()`.
- **Read:** retrieve students with `db.query(Student).all()`.
- **Update:** find a student and change their score.
- **Delete:** find a student and remove the record.

The create, read, and update examples are currently commented out in `SRC/app.py`. The delete example is active and attempts to delete the student whose ID is `2` whenever the script runs. Comment out that block if you do not want records to be deleted when running the application.

## Notes

- The SQLite database is local to the machine. A fresh database will be created automatically when needed.
- The `.gitignore` file excludes virtual environments, Python cache files, and local SQLite database files. Do not commit a database containing personal or sensitive data.
- This is a learning/demo project, not a production-ready student management system.
