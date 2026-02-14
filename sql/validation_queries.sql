from pyspark.sql.functions import date_format, sum

def generate_revenue_report(spark, bucket_name):
    # Load Cleaned Silver Tables
    orders = spark.read.parquet(f"s3a://{bucket_name}/silver/orders_cleaned.parquet")
    items = spark.read.parquet(f"s3a://{bucket_name}/silver/items_cleaned.parquet")

    // Aggregation
    df_gold = orders.join(items, "order_id", "left") \
        .groupBy(date_format("order_purchase_timestamp", "yyyy-MM-dd").alias("order_date")) \
        .agg(sum("price").alias("daily_revenue")) \
        .orderBy("order_date")

    # Save to Gold Layer
    df_gold.write.mode("overwrite").parquet(f"s3a://{bucket_name}/gold/daily_revenue_report.parquet")