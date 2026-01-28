import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_PATH = Path("data/processed/books_ml_ready.csv")

def load_data():
    return pd.read_csv(DATA_PATH)

def plot_publish_year_distribution(df):
    plt.figure()
    plt.hist(df["first_publish_year"], bins=15)
    plt.xlabel("Publish Year")
    plt.ylabel("Number of Books")
    plt.title("Distribution of Book Publish Years")
    plt.show()

def plot_book_age_vs_editions(df):
    plt.figure()
    plt.scatter(df["book_age"], df["edition_count"])
    plt.xlabel("Book Age")
    plt.ylabel("Edition Count")
    plt.title("Book Age vs Edition Count")
    plt.show()

def plot_edition_count_bar(df):
    plt.figure()
    df["edition_count"].value_counts().sort_index().plot(kind="bar")
    plt.xlabel("Edition Count")
    plt.ylabel("Number of Books")
    plt.title("Edition Count Distribution")
    plt.show()

def plot_correlation(df):
    plt.figure()
    corr = df.corr()
    plt.imshow(corr)
    plt.colorbar()
    plt.xticks(range(len(corr.columns)), corr.columns, rotation=45)
    plt.yticks(range(len(corr.columns)), corr.columns)
    plt.title("Feature Correlation Heatmap")
    plt.show()

def main():
    df = load_data()

    plot_publish_year_distribution(df)
    plot_book_age_vs_editions(df)
    plot_edition_count_bar(df)
    plot_correlation(df)

if __name__ == "__main__":
    main()
