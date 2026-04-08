# 🚀 SSIS-Style ETL Data Warehouse (Airflow + SQL)

## 📌 Problem Statement
Simulate an enterprise ETL system that processes sales data with potential data quality issues.

## 🧠 Solution
Designed a multi-stage ETL pipeline using Apache Airflow to replicate SSIS-style workflows:
- Ingestion
- Transformation
- Load

## 🧱 Architecture
Source → Staging → Transformation → Data Warehouse

## ⚙️ Tech Stack
- Python
- PostgreSQL
- Apache Airflow
- SQL
- Docker

## 🔄 ETL Tracks
1. Ingestion (Python → staging table)
2. Transformation (SQL validation & cleansing)
3. Load (Fact table aggregation)

## ⭐ Key Highlights
✔ SSIS-style ETL pipeline  
✔ Data validation logic  
✔ Star schema warehouse  
✔ Airflow orchestration  
✔ Dockerized environment  

## 🔁 SSIS Equivalent
- SSIS Packages → Airflow DAG  
- Control Flow → Airflow tasks  
- Data Flow → SQL transformations  

## ▶️ Run Project
```bash
docker compose up -d