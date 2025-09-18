from db_config import get_connection
import pandas as pd
from datetime import date
from data_generating import separator

def load_users_to_dataframe():
    conn = get_connection()
    query = "SELECT * FROM users"
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

df = load_users_to_dataframe()

def calculate_age(birth_date):
    today = date.today()
    age = today.year - birth_date.year 
    if (today.month, today.day) <= (birth_date.month, birth_date.day):
        age -= 1     #Corrects age if birthday didn't happen yet this year
    return age

def age_category(age):
    if age <= 3:
        return 'Baby'
    elif age <= 12:
        return 'Child'
    elif age <= 19:
        return 'Teen'
    elif age <= 30:
        return 'Young Adult'
    elif age <= 60:
        return 'Adult'
    else:
        return 'Senior'


def show_pandas_dataframe():
    load_users_to_dataframe()
    separator()
    print("Dataframe loaded from 'users' table:")
    def add_age_column_to_dataframe(df):
        df['age'] = df['birth_date'].apply(calculate_age)
      
    def add_age_category_column(df):
        df['age_category'] = df['age'].apply(age_category)
    
    def get_email_domain(df):
        df['email_domain'] = df['email'].str.split('@').str[1]
    
    add_age_column_to_dataframe(df)
    add_age_category_column(df)
    get_email_domain(df)
    return df


def most_common_names(df):
    separator()
    print("List of 10 most common first names:")
    common_names = df['full_name'].str.split().str[0].value_counts().head(10)
    return common_names #Gets 10 most common first names


def count_average_age(df):
    average_age = df['age'].mean().round(1)
    separator()
    print(f"Average age of users: {average_age}")
    


def count_users_by_age_category(df):
    age_category_count = df['age_category'].value_counts()
    separator()
    print("User count by age category:")
    print(age_category_count)
    
