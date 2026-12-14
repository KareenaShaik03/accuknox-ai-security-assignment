import csv
import sqlite3
import os

# Configuration
CSV_FILE = "users.csv"
DB_NAME = "users.db"


# STEP 1: Create database and table
def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    conn.commit()
    return conn


# STEP 2: Read CSV and insert records
def insert_users(conn):
    cursor = conn.cursor()

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["name"].strip()
            email = row["email"].strip()

            if name and email:
                cursor.execute("""
                    INSERT OR IGNORE INTO users (name, email)
                    VALUES (?, ?)
                """, (name, email))

    conn.commit()

# STEP 3: Retrieve and display records
def display_users(conn):
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, name, email
        FROM users
        ORDER BY id
    """)

    records = cursor.fetchall()

    print("\nUsers stored in SQLite database")
    print("-" * 55)

    for user_id, name, email in records:
        print(f"ID: {user_id} | Name: {name} | Email: {email}")

    print("-" * 55)
    print(f"Total users stored: {len(records)}")


# MAIN PROGRAM
def main():
    conn = None

    try:
        print("Database location:", os.path.abspath(DB_NAME))

        conn = create_database()
        insert_users(conn)

        print("CSV records successfully inserted into SQLite.")

        display_users(conn)

    except (sqlite3.Error, OSError, KeyError) as e:
        print("Error:", e)

    finally:
        if conn is not None:
            conn.close()


if __name__ == "__main__":
    main()
