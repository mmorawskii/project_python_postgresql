import argparse
import time
from db_init import create_database_if_not_exists, create_table_users_if_not_exists
from data_generating import generate_fake_users, insert_users
from analysis_SQL import(get_average_age,
                        display_20_oldest_users,
                        get_users_count,
                        print_all_users,
                        check_head)
from analysis_pandas import (show_pandas_dataframe,
                            most_common_names,
                            count_average_age,
                            count_users_by_age_category)



#To run analysis functions, uncomment the import lines above and call the functions below

def init_database():
    print("Initializing database and a table if they do not exist...")
    create_database_if_not_exists()
    time.sleep(1) # Give it a moment to ensure the database was created
    create_table_users_if_not_exists()
    print("Initialization complete.")

#init_database() #Ensure DB and table exist before inserting data


def insert_fake_data(num_users=100):
    print(f"Inserting {num_users} fake users into the 'users' table...")
    users = generate_fake_users(num_users)
    insert_users(users)
    print("Data insertion complete.")

insert_fake_data(100) #Insert 100 fake users into 'users' table


def run_analysis_SQL():
    print("Running SQL analysis...")
    print(check_head()) #Display first 5 rows of 'users' table
    get_average_age()
    display_20_oldest_users()
    get_users_count()
    #print_all_users()

run_analysis_SQL()


def run_analysis_pandas():
    print("Running Pandas analysis...")
    df = show_pandas_dataframe()
    print(df.head()) #Display first 5 rows of dataframe 
    print(most_common_names(df))
    count_average_age(df)
    count_users_by_age_category(df)

run_analysis_pandas()


def main():   
    parser = argparse.ArgumentParser(description="Project: PostgreSQL + Pandas")
    parser.add_argument('--init-db', action='store_true', help="Initialize the database and create the users table")
    parser.add_argument('--run-analysis-sql', action='store_true', help="Run SQL analysis functions")
    parser.add_argument('--run-analysis-pandas', action='store_true', help="Run Pandas analysis functions")
    args= parser.parse_args()

    if args.init_db:
        init_database()
    if args.run_analysis_sql:
        run_analysis_SQL()
    if args.run_analysis_pandas:
        run_analysis_pandas()

    # Main function lets you run any of the three main functionalities via command-line arguments:
    # --init-db to initialize the database and create the users table
    # --run-analysis-sql to run SQL analysis functions
    # --run-analysis-pandas to run Pandas analysis functions

if __name__ == "__main__":
    main()

