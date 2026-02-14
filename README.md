Scalable E-Commerce Data Lakehouse: From Raw Data to Business Intelligence

Hey there! This project is a deep dive into building a Modern Data Lakehouse. Instead of just moving data from point A to point B, I wanted to build a system that mirrors how top-tier companies like Amazon or Intuit handle their data: Scalable, Clean, and Ready for Analytics.

I’ve moved away from the "Traditional ETL" (which can be rigid and expensive) and implemented a Medallion Architecture. This ensures that even if the raw data is messy, the business insights remain 100% accurate.

Tools Required :

I chose these specific tools because they balance heavy-duty processing power with cost-effective cloud storage:

Compute: Apache Spark (PySpark) via Google Colab Pro—perfect for distributed processing.

Storage: AWS S3—the backbone of our Data Lake.

Governance: AWS Glue—used to crawl our data and build a searchable schema.

Analytics: Amazon Athena—allowing us to query our S3 files using standard SQL.

The Architecture : 

I organized the S3 bucket into three distinct zones to ensure data integrity:

bronze/ (The Raw Zone): This is where the "untouched" CSV files land. It’s our permanent record of what the data looked like at the source.

silver/ (The Cleaned Zone): Here, Spark does the heavy lifting. We remove duplicates, fix null values, and convert everything to Parquet format for better performance.

gold/ (The Insight Zone): This is the high-value layer. We join multiple tables to create business-ready datasets, like daily revenue reports.


Project Roadmap :

1. scripts/environment_setup.py
This is the "handshake" between the local environment and the cloud. It initializes the Spark Session and securely configures the AWS Hadoop connectors so Spark can read/write directly to S3.

2. scripts/data_cleansing_standardization.py
This is where the "Engineering" happens.

Schema Enforcement: Ensuring data types are correct.

Deduplication: Removing redundant records to keep the data lean.

Standardization: Converting string dates into actual Timestamp objects.

3. scripts/data_transformation_analytics.py
This script focuses on Relational Logic. It joins the Orders and Items datasets to calculate aggregate business metrics (like Revenue) and saves them in the Gold layer.

4. sql/validation_queries.sql
A collection of SQL scripts used in Amazon Athena to verify that our pipeline produced the correct results.

How to Use This :


Upload your raw CSVs to the bronze/ folder.

Run the Cleansing script to populate the silver/ layer.

Run the Transformation script to generate the gold/ report.

Run the AWS Glue Crawler to see your data appear as a SQL table in Athena.