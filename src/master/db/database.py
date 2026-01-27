import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "hanet.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS system_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        key TEXT,
        value Text
    )
    """)

    conn.commit()
    conn.close()

def log_value(key, value):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO system_log (key, value)
        VALUES (?, ?)
    """, (key, value))

    conn.commit()
    conn.close()