import requests
import sqlite3
from pathlib import Path

# Paths
DB_PATH = Path("database/database.db")
API_URL = "https://openlibrary.org/search.json?q=python"


def fetch_books():
    response = requests.get(API_URL)
    response.raise_for_status()
    data = response.json()
    return data["docs"][:20]  # take first 20 books


def create_table(cursor):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            author TEXT,
            first_publish_year INTEGER,
            edition_count INTEGER
        )
    """)



def insert_books(cursor, books):
    for book in books:
        title = book.get("title", "Unknown")
        author = book.get("author_name", ["Unknown"])[0]
        publish_year = book.get("first_publish_year")
        edition_count = book.get("edition_count", 0)

        cursor.execute("""
            INSERT INTO books (title, author, first_publish_year, edition_count)
            VALUES (?, ?, ?, ?)
        """, (title, author, publish_year, edition_count))



def main():
    books = fetch_books()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    create_table(cursor)
    insert_books(cursor, books)

    conn.commit()
    conn.close()

    print("Book data fetched from API and stored in SQLite")


if __name__ == "__main__":
    main()
