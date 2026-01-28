import sqlite3
import pandas as pd
from pathlib import Path
from datetime import datetime

DB_PATH = Path("database/database.db")
OUTPUT_PATH = Path("data/processed/books_ml_ready.csv")

def fetch_books():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM books", conn)
    conn.close()
    return df

def preprocess(df):
    print("📌 Columns found in DB:", df.columns.tolist())

    # Handle publish year column safely
    if "publish_year" in df.columns:
        year_col = "publish_year"
    elif "first_publish_year" in df.columns:
        year_col = "first_publish_year"
    else:
        raise ValueError("No publish year column found!")

    df = df.dropna(subset=[year_col])
    df[year_col] = df[year_col].astype(int)

    from datetime import datetime
    current_year = datetime.now().year

    df["book_age"] = current_year - df[year_col]
    df["title_length"] = df["title"].apply(len)
    df["author_name_length"] = df["author"].apply(len)
    df["has_multiple_editions"] = df["edition_count"].apply(
        lambda x: 1 if x > 1 else 0
    )

    df_ml = df[
        [
            year_col,
            "book_age",
            "edition_count",
            "title_length",
            "author_name_length",
            "has_multiple_editions"
        ]
    ]

    return df_ml


def save(df):
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)
    print("Book ML-ready dataset created")

def main():
    df = fetch_books()
    df_ml = preprocess(df)
    save(df_ml)

if __name__ == "__main__":
    main()
