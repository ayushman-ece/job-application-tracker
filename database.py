
import sqlite3
from pathlib import Path

import pandas as pd


# -------------------- DATABASE CONFIGURATION --------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "applications.db"


# -------------------- DATABASE CONNECTION --------------------

def get_connection():
    """Create and return a database connection."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    return sqlite3.connect(DB_PATH)


# -------------------- INITIALIZE DATABASE --------------------

def initialize_database():
    """Create the applications table if it does not exist."""

    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT NOT NULL,
                role TEXT NOT NULL,
                location TEXT,
                job_url TEXT,
                applied_date TEXT NOT NULL,
                status TEXT NOT NULL,
                follow_up_date TEXT,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


# -------------------- ADD APPLICATION --------------------

def add_application(data):
    """Insert a new job application."""

    with get_connection() as conn:
        conn.execute("""
            INSERT INTO applications (
                company,
                role,
                location,
                job_url,
                applied_date,
                status,
                follow_up_date,
                notes
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, data)


# -------------------- FETCH APPLICATIONS --------------------

def get_applications():
    """Fetch all applications as a Pandas DataFrame."""

    with get_connection() as conn:
        return pd.read_sql_query("""
            SELECT *
            FROM applications
            ORDER BY applied_date DESC, id DESC
        """, conn)


# -------------------- UPDATE APPLICATION STATUS --------------------

def update_status(application_id, new_status):
    """Update the status of an existing application."""

    with get_connection() as conn:
        cursor = conn.execute("""
            UPDATE applications
            SET status = ?
            WHERE id = ?
        """, (new_status, application_id))

        return cursor.rowcount > 0


# -------------------- DELETE APPLICATION --------------------

def delete_application(application_id):
    """Delete an application using its ID."""

    with get_connection() as conn:
        cursor = conn.execute("""
            DELETE FROM applications
            WHERE id = ?
        """, (application_id,))

        return cursor.rowcount > 0
