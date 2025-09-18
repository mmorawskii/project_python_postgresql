import psycopg2
from db_config import get_connection, get_connection_before_db_creation

def create_database_if_not_exists():
    conn = get_connection_before_db_creation()
    conn.autocommit = True
    cur = conn.cursor()
 
    cur.execute("SELECT 1 FROM pg_database WHERE datname = 'project_python_postgres'")
    exists = cur.fetchone()
    if not exists:
        cur.execute("CREATE DATABASE project_python_postgres")
    cur.close()
    conn.close()
    

def create_table_users_if_not_exists():
    try:
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS users(
                id SERIAL PRIMARY KEY,
                full_name VARCHAR(50) NOT NULL,
                email VARCHAR(100) NOT NULL UNIQUE,
                phone_number VARCHAR(50),
                birth_date DATE NOT NULL
            )
        """)

        conn.commit()
        print("'users' table created or already exists")

    except psycopg2.Error as e:
        print(f"Error while creating 'users' table: {e}")

    finally:
        cur.close()
        if conn:
            conn.close()
    
    