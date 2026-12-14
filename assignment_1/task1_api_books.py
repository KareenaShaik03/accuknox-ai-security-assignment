import requests
import sqlite3



######API AND DATABASE CONFIGURATION#####
API_URL = "https://openlibrary.org/search.json?q=python&limit=10&fields=key,title,author_name,first_publish_year"
DB_NAME = "books.db"


## STEP 1: Fetch books from the api
def fetch_books():
    response = requests.get(API_URL,timeout=200)
    response.raise_for_status()  

    data = response.json() 
    books = []

    for item in data.get("docs",[]):
        book_key = item.get("key")
        title = item.get("title","Unknown")
        authors = item.get("author_name",[])
        author = ",".join(authors) if authors else "Unknown"
        year = item.get("first_publish_year")

        if book_key:
            books.append((book_key,title,author,year))

    return books 

## STEP 2: Create a database and a table to store the books
def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_key TEXT PRIMARY KEY,
            title TEXT,
            author TEXT,
            publication_year INTEGER
        )
    """)

    conn.commit()
    return conn

### STEP 3: Insert books into SQLite
def store_books(conn,books):
    cursor = conn.cursor()

    cursor.executemany("""
        INSERT OR REPLACE INTO books
        (book_key,title,author,publication_year)
        VALUES (?,?,?,?)""",books)

    conn.commit()

### STEP 4: Retrieve and display books
def display_books(conn):
    
    cursor = conn.cursor()

    cursor.execute("""
        SELECT title, author, publication_year
        FROM books
    """)

    records = cursor.fetchall()

    print("\nBooks stored in SQLite database:")
    print("-" * 65)

    for title, author, year in records:
        print(f"Title: {title}")
        print(f"Author: {author}")
        print(f"Publication Year: {year if year is not None else 'Unknown'}")
        print("-" * 65)

    print(f"Total books retrieved: {len(records)}")


def main():
    conn = None

    try:
        books = fetch_books()
        print(f"Successfully fetched {len(books)} books from API.")

        conn = create_database()
        store_books(conn, books)

        print("Books successfully stored in SQLite.")

        display_books(conn)

    except requests.RequestException as e:
        print("API error:", e)

    except sqlite3.Error as e:
        print("Database error:", e)

    finally:
        if conn is not None:
            conn.close()


if __name__ == "__main__":
    main()

    