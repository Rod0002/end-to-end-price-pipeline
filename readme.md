# 📊 Price Intelligence Pipeline

> **Status:** 🚧 Work in Progress (Currently in Phase 2 - Data Modeling and CI/CD)

An end-to-end data engineering pipeline built to extract, transform, and serve price data. This project implements a **Medallion Architecture** to ensure data quality, scalability, and governance from day one.

## 🛠️ Tech Stack

*   **Ingestion:** Python (requests, pandas)
*   **Storage:** PostgreSQL (Raw and Analytical layers)
*   **Transformation:** dbt (Data Build Tool)
*   **Orchestration:** Airflow / Prefect *(Upcoming)*
*   **Serving & BI:** Flask (REST API) & BI Dashboards *(Upcoming)*[cite: 1]
*   **Infrastructure:** Docker & GitHub Actions (CI/CD)[cite: 1]

## 🏗️ Architecture (Medallion)

This pipeline follows the Medallion data design pattern:
1.  **🥉 Bronze Layer (Raw):** Python scripts consume external APIs and load raw data directly into PostgreSQL, ensuring idempotency and error handling.
2.  **🥈 Silver Layer (Staging):** `dbt` cleans, deduplicates, and standardizes the raw data.
3.  **🥇 Gold Layer (Marts):** `dbt` models the data into a Star Schema (Fact and Dimension tables) optimized for analytical queries and BI consumption[cite: 1].

## ⚙️ CI/CD & Data Governance

To maintain a high standard of code and data quality, this repository uses **GitHub Actions** for continuous integration:
*   **Python Linting:** `flake8` enforces code quality and syntax standards on all ingestion scripts.
*   **dbt Validation:** Automated checks run on every push to validate the integrity of the data models and structural configurations.

## 🚀 How to Run (Locally)

*(Full setup instructions will be provided once Docker containerization is completed in Phase 4[cite: 1])*

```bash
# Clone the repository
git clone [https://github.com/Rod0002/end-to-end-price-pipeline.git](https://github.com/Rod0002/end-to-end-price-pipeline.git)

# Navigate to the project folder
cd end-to-end-price-pipeline