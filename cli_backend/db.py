# Database connection logic (SQLite/Postgres)

import sqlite3
# TODO: Add Postgres support if needed

DB_PATH = 'database.db'

def get_connection():
    return sqlite3.connect(DB_PATH)
