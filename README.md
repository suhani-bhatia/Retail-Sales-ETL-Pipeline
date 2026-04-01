# Retail-Sales-ETL-Pipeline
Automated ETL pipeline with data quality validation, reporting, and Tableau dashboard for retail transaction analytics.
# ETL Workflows for Automated Retail Data Processing and Analytics

## Overview
This project implements an automated ETL (Extract, Transform, Load) pipeline for processing large-scale retail transaction data. The system focuses on data cleaning, validation, aggregation, and reporting, enabling reliable analytics and dashboard-driven insights.

The pipeline transforms raw transactional data into structured outputs suitable for business intelligence and performance monitoring.

---

## Dataset
- ~540K+ retail transaction records
- Features include:
  - Invoice Date
  - Customer ID
  - Country
  - Quantity
  - Unit Price

---

## Key Features

### 1. Data Extraction
- Reads raw transactional data from CSV
- Handles large-scale datasets efficiently

### 2. Data Transformation
- Duplicate removal
- Missing value handling
- Invalid transaction filtering (negative quantity/price)
- Feature engineering:
  - Sales Amount = Quantity × Unit Price
  - Invoice Month extraction

### 3. Data Validation
- Ensures data consistency and integrity
- Generates a cleaned dataset of **524K+ records**
- Produces a data quality report

### 4. Data Aggregation & Analysis
- Monthly revenue trends
- Country-wise sales distribution
- Customer-level revenue analysis

### 5. Reporting
- Automated summary report including:
  - Total Revenue (~$10.6M)
  - Total Records
  - Unique Customers (~4.3K)
  - Top countries by sales

---

## Tech Stack
- **Python**
- Pandas, NumPy
- Matplotlib (for visualization)
- Tableau (for dashboarding)

---

## Project Structure

---

## How It Works

1. **Extract**
   - Load raw retail data

2. **Transform**
   - Clean and validate data
   - Generate new features

3. **Load**
   - Save cleaned dataset
   - Generate reports and visual outputs

4. **Dashboarding**
   - Load processed data into Tableau
   - Create KPI and trend dashboards

---

## Dashboard

The Tableau dashboard provides an overview of:
- KPI summary (Revenue, Orders, Customers)
- Monthly revenue trends
- Top countries by revenue
- Top customers by revenue

<img width="964" height="799" alt="image" src="https://github.com/user-attachments/assets/6ff90394-fc42-46e9-89b4-b6c6a3520604" />


---

## Key Insights
- Revenue peaks observed in later months of the year
- Sales heavily concentrated in specific regions (e.g., UK)
- A small set of customers contributes significantly to total revenue

---

## Future Improvements
- Real-time data ingestion
- Automated scheduling of ETL workflows
- Alerting system for anomalies
- Integration with cloud data storage

---

## Author
Suhani Bhatia
