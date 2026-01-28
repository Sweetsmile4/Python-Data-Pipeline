import sqlite3
import csv
from pathlib import Path

# Paths
CSV_PATH = Path("data/raw/users.csv")
DB_PATH = Path("database/database.db")


def create_table(cursor):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT
        )
    """)


def insert_csv_data(cursor):
    with open(CSV_PATH, newline='', encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cursor.execute(
                "INSERT INTO users (name, email) VALUES (?, ?)",
                (row["name"], row["email"])
            )


def main():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    create_table(cursor)
    insert_csv_data(cursor)

    conn.commit()
    conn.close()
    print("CSV data inserted into SQLite database successfully")


if __name__ == "__main__":
    main()
