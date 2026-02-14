# 🚀 Scalable E-Commerce Data Lakehouse
### **Automated ETL Pipeline & Analytical Modeling**

---

## **Project Overview**
This project is a deep-dive into building a **Modern Data Lakehouse**. Instead of just moving data, I built a system that mirrors how top-tier tech companies handle data: **Scalable, Clean, and Ready for Analytics.** I implemented a **Medallion Architecture** (Bronze, Silver, Gold) to ensure that even if the raw data is messy, the final business insights remain 100% accurate.

---

## **Tools Used**
I chose these tools because they balance heavy-duty processing power with cost-effective cloud storage:

* **Compute Engine:** Apache Spark (PySpark) via Google Colab Pro.
* **Storage Layer:** AWS S3 (The backbone of our Data Lake).
* **Data Governance:** AWS Glue (Automated Cataloging & Schema discovery).
* **Analytics Layer:** Amazon Athena (Serverless SQL queries).

---

## **The Architecture**
I organized the S3 bucket into three distinct zones to ensure data integrity:

* **Bronze (Raw Zone):** Stores untouched CSV files. This is our "Single Source of Truth."
* **Silver (Cleaned Zone):** Spark handles deduplication, null-value removal, and converts files to **Parquet** format.
* **Gold (Insight Zone):** Final aggregated tables (e.g., Daily Revenue) ready for business dashboards.

---

## **Engineering Workflow**
I’ve broken the system down into functional scripts for better maintainability:

1.  **`environment_setup.py`**: Configures the secure handshake between Spark and AWS S3.
2.  **`data_cleansing_standardization.py`**: Runs schema enforcement and data quality checks to move data from Bronze to Silver.
3.  **`data_transformation_analytics.py`**: Executes relational joins and calculates complex business metrics for the Gold layer.
4.  **`validation_queries.sql`**: SQL scripts used to verify warehouse accuracy within Amazon Athena.

---

## **How to Run This Project**
* **Step 1:** Upload your raw e-commerce CSVs into the S3 `bronze/` folder.
* **Step 2:** Execute the cleansing script to standardize the data into Parquet.
* **Step 3:** Run the transformation script to generate business reports.
* **Step 4:** Run the AWS Glue Crawler to make the data searchable via SQL in Athena.

---
