import psycopg2
from psycopg2 import sql

# Update these with your actual database credentials
DB_CONFIG = {
    'dbname': 'builderpulse',
    'user': 'bp_user',
    'password': 'Info@123',
    'host': 'localhost',
    'port': 5432
}

def get_connection():
    """
    Initialize and return a connection to PostgreSQL (v18+).
    """
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        print("[DB] PostgreSQL connection established.")
        return conn
    except Exception as e:
        print(f"[DB] Connection failed: {e}")
        return None

if __name__ == "__main__":
    # Test connection
    conn = get_connection()
    if conn:
        conn.close()
        print("[DB] Connection closed.")
