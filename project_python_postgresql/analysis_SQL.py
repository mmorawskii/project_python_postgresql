import psycopg2
import pandas as pd
from db_config import get_connection
from data_generating import separator

def check_head():
    conn = get_connection()
    query = "SELECT * FROM users"
    df = pd.read_sql_query(query, conn)
    conn.close()
    separator()
    print("First 5 rows of 'users' table:")
    return df.head()
    


def print_all_users():
    conn = get_connection()
    query= "SELECT * FROM users"
    df = pd.read_sql_query(query, conn)
    conn.close()
    separator()
    print("All users list in 'users' table:")
    return df
    

def get_users_count():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT (*) FROM users")
    count = cur.fetchone()[0]
    separator()
    print(f"Amount of users:  {count}") 
    conn.close()



def display_20_oldest_users():
    conn = get_connection()
    cur = conn.cursor()
    query = """SELECT full_name,
            EXTRACT(YEAR FROM age(current_timestamp, birth_date))::INT AS age
            FROM users ORDER BY age DESC LIMIT 20;"""  #Delete LIMIT 20, to display all users
    cur.execute(query)
    rows = cur.fetchall()
    separator()
    print("List of 20 oldest users:")
    for row in rows:
        print(row)
    conn.close()



def get_average_age():
    conn = get_connection()
    cur = conn.cursor()
    query = """SELECT ROUND(AVG(EXTRACT(YEAR FROM age(current_timestamp, birth_date))),1) AS average_age
            FROM users;"""
    cur.execute(query)
    average_age = cur.fetchone()[0]
    separator()
    print(f"Average age of users: {average_age}")
    conn.close()




    
    








