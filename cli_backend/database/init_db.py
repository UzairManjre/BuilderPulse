import psycopg2
from psycopg2 import sql
from connection import get_connection

# Read SQL from file
SQL_FILE = "cli_backend/database/create_tables.sql"

def run_schema():
    conn = get_connection()
    if not conn:
        print("[DB] Could not connect to database.")
        return
    try:
        with open(SQL_FILE, "r", encoding="utf-8") as f:
            sql_commands = f.read()
        with conn.cursor() as cur:
            cur.execute(sql.SQL(sql_commands))
            conn.commit()
            print("[DB] Tables created or already exist.")
    except Exception as e:
        print(f"[DB] Error running schema: {e}")
    finally:
        conn.close()
        print("[DB] Connection closed.")

if __name__ == "__main__":
    run_schema()
