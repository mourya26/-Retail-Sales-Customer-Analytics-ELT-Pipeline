# Retail Sales & Customer Analytics ELT Pipeline

## Overview
This project simulates a real-world retail data engineering workflow where raw transactional data from multiple sources is transformed into an analytics-ready data warehouse.

The pipeline follows an ELT approach with strong emphasis on data quality, modeling, and idempotent loading.

---

## Architecture
Raw CSV data is ingested, validated, transformed using Python, and loaded into a PostgreSQL data warehouse designed using a star schema.

Layers:
- Raw Layer: Source CSV files
- Clean Layer: Validated and standardized datasets
- Warehouse Layer: Fact and dimension tables

---

## Data Model
- Fact Table: `fact_sales`
- Dimension Tables:
  - `dim_customer`
  - `dim_product`
  - `dim_store`
  - `dim_date`

The model supports analytical queries such as revenue trends, customer lifetime value, and product performance.

---

## Data Quality & Validation
- Schema validation during extraction
- Duplicate removal
- Null handling with defaults
- Referential integrity enforcement
- Business rule validation (quantity, revenue checks)

---

## Analytics Use Cases
- Monthly revenue by region
- Top-performing products
- Customer lifetime value analysis
- Average order value by store

---

## Tech Stack
- Python (pandas)
- PostgreSQL
- SQL
- GitHub

---

## How to Run
1. Generate synthetic data  
2. Run extract, transform, and load scripts  
3. Execute analytics queries on PostgreSQL  

---

## Key Learnings
- Designing ELT pipelines
- Data modeling using star schema
- Writing production-grade SQL
- Debugging real ETL failures
