import sqlite3

def setup_database():
    # 1. Connect to the database (it will create the file if it doesn't exist)
    connection = sqlite3.connect('social_media.db')
    cursor = connection.cursor()

    # 2. Open and read the blueprint (schema.sql) we just made
    with open('schema.sql', 'r') as f:
        sql_script = f.read()

    # 3. Run the SQL code to create the tables
    try:
        cursor.executescript(sql_script)
        print("Database initialized successfully!")
    except sqlite3.Error as e:
        print(f"An error occurred: {e}")

    # 4. Save (commit) and close
    connection.commit()
    connection.close()

if __name__ == "__main__":
    setup_database()
