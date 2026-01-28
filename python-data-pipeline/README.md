# 📊 Python Data Pipeline with API, SQLite, and ML Preparation

## 🚀 Project Overview

This project demonstrates an **end-to-end data pipeline** built using Python. It covers the complete journey of data — from **fetching data from a real-world REST API**, storing it in a **SQLite database**, performing **data preprocessing and feature engineering**, and finally generating **ML-ready datasets and visualizations**.

The project is designed as a **learning-focused yet industry-aligned** implementation, suitable for beginners aiming to understand **data engineering + ML fundamentals**.

---

## 🎯 Key Objectives

* Fetch real data from a public REST API
* Store structured data in a relational database (SQLite)
* Clean and preprocess data using Pandas
* Engineer meaningful numerical features for ML
* Perform Exploratory Data Analysis (EDA) using visualizations

---

## 🧱 Project Structure

```
python-data-pipeline/
│
├── data/
│   ├── raw/
│   │   └── users.csv
│   └── processed/
│       ├── users_ml_ready.csv
│       └── books_ml_ready.csv
│
├── database/
│   └── database.db
│
├── scripts/
│   ├── csv_to_sqlite.py
│   ├── books_api_to_sqlite.py
│   ├── books_preprocess_ml.py
│   └── books_visualization.py
│
├── README.md
├── requirements.txt
```

---

## 🌍 Data Sources

### 1️⃣ Open Library API

* Endpoint: `https://openlibrary.org/search.json?q=python`
* Data retrieved:

  * Book title
  * Author name
  * First publish year
  * Edition count

### 2️⃣ CSV Dataset

* User data containing name and email
* Used to demonstrate CSV → Database ingestion

---

## 🔄 Data Pipeline Workflow

### Step 1: API Data Ingestion

* Fetches book data from Open Library API
* Parses JSON response
* Stores data into a SQLite database

### Step 2: CSV to SQLite

* Reads raw CSV file
* Inserts records into SQLite table

### Step 3: Data Preprocessing & Feature Engineering

* Removes missing or duplicate data
* Converts data into numerical features
* Creates ML-friendly attributes such as:

  * Book age
  * Title length
  * Author name length
  * Multiple edition indicator

### Step 4: ML-ready Dataset Creation

* Outputs clean, numerical CSV files
* Ready for ML model training

### Step 5: Exploratory Data Analysis (EDA)

* Visualizes trends and relationships using Matplotlib
* Includes:

  * Publish year distribution
  * Book age vs edition count
  * Feature correlation heatmap

---

## 🧠 ML Concepts Applied

* Feature engineering
* Data cleaning
* Numerical encoding
* Exploratory Data Analysis (EDA)
* Data pipeline design

---

## 🛠️ Technologies Used

* **Python 3**
* **SQLite** (Database)
* **Pandas** (Data manipulation)
* **Matplotlib** (Visualization)
* **Requests** (API handling)

---

## ▶️ How to Run the Project

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run CSV to database ingestion:

```bash
python scripts/csv_to_sqlite.py
```

3. Fetch and store API data:

```bash
python scripts/books_api_to_sqlite.py
```

4. Preprocess data for ML:

```bash
python scripts/books_preprocess_ml.py
```

5. Generate visualizations:

```bash
python scripts/books_visualization.py
```

---

## 📌 Learning Outcomes

* Understanding real-world data inconsistencies
* Designing robust data pipelines
* Working with APIs and databases together
* Preparing datasets for ML workflows
* Performing data-driven analysis using visualization

---

## 📈 Future Enhancements

* Train ML models on processed datasets
* Add NLP-based text feature extraction
* Integrate vector databases for semantic search
* Deploy pipeline using cloud services

---

## 👤 Author

**Madhusmita Talukdar**
B.Tech CSE | Aspiring AI/ML Engineer

---

## ⭐ Final Note

This project was built with a **learning-first mindset**, focusing on clarity, correctness, and real-world relevance. It reflects practical data engineering and ML preparation skills expected in entry-level AI/ML roles.

## 🏗️ Project Architecture Diagram

### 🔹 ASCII Architecture Diagram

```
┌──────────────┐
│   External   │
│     API      │
│ (Data Source)│
└──────┬───────┘
       │  API Request (JSON)
       ▼
┌──────────────┐
│   Python     │
│ Data Fetcher │
│ (requests)  │
└──────┬───────┘
       │  Clean & Transform
       ▼
┌──────────────┐
│  Data        │
│ Processing   │
│ (Pandas)    │
└──────┬───────┘
       │  Store / Retrieve
       ▼
┌──────────────┐
│  SQLite      │
│  Database    │
└──────┬───────┘
       │  Training Data
       ▼
┌──────────────┐
│ Machine      │
│ Learning     │
│ Model        │
│ (scikit-learn)
└──────┬───────┘
       │  Predictions / Insights
       ▼
┌──────────────┐
│  Output /    │
│  Results     │
│ (Console /  │
│  Reports)    │
└──────────────┘
```

---

![ASCII Architecture Diagram](1.jpg)