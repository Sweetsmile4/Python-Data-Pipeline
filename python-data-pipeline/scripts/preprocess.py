import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path("database/database.db")
OUTPUT_PATH = Path("data/processed/users_ml_ready.csv")


def fetch_data():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM users", conn)
    conn.close()
    return df


def preprocess(df):
    # Drop duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df["name"] = df["name"].fillna("Unknown")
    df["email"] = df["email"].fillna("Unknown")

    # Feature engineering
    df["email_length"] = df["email"].apply(len)
    df["has_company_email"] = df["email"].apply(lambda x: 0 if "gmail" in x else 1)

    return df


def save(df):
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)
    print("ML-ready dataset created")


def main():
    df = fetch_data()
    df = preprocess(df)
    save(df)


if __name__ == "__main__":
    main()
