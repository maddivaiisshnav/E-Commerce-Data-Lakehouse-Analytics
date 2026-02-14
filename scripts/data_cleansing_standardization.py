from pyspark.sql.functions import to_timestamp

def cleanse_order_data(spark, bucket_name):
    input_path = f"s3a://{bucket_name}/bronze/olist_orders_dataset.csv"
    output_path = f"s3a://{bucket_name}/silver/orders_cleaned.parquet"

    df = spark.read.csv(input_path, header=True, inferSchema=True)
    df_clean = df.dropDuplicates().dropna(subset=["order_id"])
    
    df_silver = df_clean.withColumn("order_purchase_timestamp", to_timestamp("order_purchase_timestamp"))
    
    df_silver.write.mode("overwrite").parquet(output_path)
    print(f"Standardized data saved to {output_path}")