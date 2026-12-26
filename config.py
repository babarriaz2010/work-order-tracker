import sqlite3
from pathlib import Path
from contextlib import closing

DB_PATH = Path(__file__).resolve().parent / "work_orders.db"



def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn



def init_db():
    with closing(get_db_connection()) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS work_orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'new',
                priority TEXT NOT NULL DEFAULT 'medium'
                    CHECK(priority IN ('low', 'medium', 'high', 'critical')),
                assigned_technician TEXT
            )
        """)

        # Check existing database columns
        columns = {
            row["name"]
            for row in conn.execute(
                "PRAGMA table_info(work_orders)"
            ).fetchall()
        }

        # Add priority if it does not exist
        if "priority" not in columns:
            conn.execute("""
                ALTER TABLE work_orders
                ADD COLUMN priority TEXT NOT NULL DEFAULT 'medium'
                CHECK(priority IN ('low', 'medium', 'high', 'critical'))
            """)

        # Add assigned technician if it does not exist
        if "assigned_technician" not in columns:
            conn.execute("""
                ALTER TABLE work_orders
                ADD COLUMN assigned_technician TEXT
            """)

        conn.commit()