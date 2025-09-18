from faker import Faker
import psycopg2
from db_config import get_connection

def generate_fake_users(n):
    fake = Faker()
    users =[]

    for _ in range(n):
        full_name = fake.name()
        email = fake.unique.email()
        phone_number = fake.phone_number()
        birth_date = fake.date_of_birth(minimum_age=10, maximum_age=90)
        users.append((full_name, email, phone_number, birth_date))

    print(f"Successfully generated {n} fake users.")
    return users



def insert_users(users):
    conn = None
    try:
        conn = get_connection()
        cur = conn.cursor()

        insert_query = """
        INSERT INTO users (full_name, email, phone_number, birth_date)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (email) DO NOTHING;
        """

        cur.executemany(insert_query, users)
        conn.commit()

        cur.close()
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if conn:
            conn.close()

def separator():
    n = print("-" * 50)
    return n