# 🌍 ESG Data Intelligence Dashboard
![Dashboard Overview](assets/screenshots/esg_dashboard_overview.png)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/SQLite-Latest-green.svg" alt="SQLite">
  <img src="https://img.shields.io/badge/Power--BI-Professional-yellow.svg" alt="Power BI">
  <img src="https://img.shields.io/badge/Data-Engineering-orange.svg" alt="Data Engineering">
</p>

## 📌 Project Overview
An end-to-end data engineering and analytics pipeline focused on **Environmental, Social, and Governance (ESG)** metrics. This project manages the entire lifecycle of ESG data—from synthetic generation and automated cleaning to SQL-based analytical modeling and professional Power BI visualization.

---

## 🏗️ Data Architecture & Modeling
The project utilizes a Star Schema approach for optimized analytical performance.

![Data Model](assets/screenshots/data_model.png)

- **Fact Table:** `esg_metrics_clean` (Granular metric data)
- **Dimensions:** SQL Views (`v_company_scores`, `v_sector_yoy_summary`)
- **Advanced SQL:** Proficient use of CTEs and Window Functions for benchmarking.
---

## 🧮 Advanced DAX Measures
The following DAX measures were implemented to drive the core KPIs of the dashboard:

#### 1. Total CO2 Emissions
![Total CO2 DAX](assets/screenshots/total_co2_dax.png)

#### 2. Average ESG Score
![Avg ESG Score DAX](assets/screenshots/avg_esg_score_dax.png)

#### 3. Total Sustainability Investment
![Sustainability Investment DAX](assets/screenshots/sustainability_investment_dax.png)

---

---

## 🛠️ Tech Stack & Automation
- **Data Engineering:** Python (Pandas) for synthetic generation and missing value imputation.
- **Database Layer:** SQLite for high-performance querying and analytical view creation.
- **Visualization:** Power BI Desktop for interactive dashboarding.
- **Automation:** Fully automated via `run_pipeline.py`.

## 📊 Dataset Specifications
- **Volume:** 3,000+ rows of historical data (2019-2023).
- **Scope:** 60 companies across 6 high-impact sectors.
- **Features:** Includes simulated **Public Sentiment Scores** for qualitative analysis.

---

## 📂 Project Structure
```bash
├── assets/                  # Project images and screenshots
├── esg_gen.py               # Synthetic data engine
├── clean_data.py            # Pandas-based cleaning & imputation logic
├── create_views.py          # SQL modeling and view creation
├── run_pipeline.py          # Master automation script (Run this first!)
├── data_quality_report.py   # Automated QA assessment
├── esg_analytics_suite.sql  # Professional SQL query library
└── requirements.txt         # Project dependencies
```

---

## 🚀 Getting Started
1. **Clone the repository.**
2. **Install dependencies:** `pip install -r requirements.txt`
3. **Run the pipeline:** `python run_pipeline.py`
4. **Explore the data:** Open the generated `esg_data.db` or check the `data_quality_summary.md`.

---

> [!NOTE]
> **Portfolio Context:** This project demonstrates the ability to build scalable data pipelines, maintain high data quality standards, and extract actionable business insights using SQL and visual analytics.
