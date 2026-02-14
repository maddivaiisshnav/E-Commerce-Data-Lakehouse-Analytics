import os
import getpass
from pyspark.sql import SparkSession

def setup_spark():
    # Environment variables
    os.environ["JAVA_HOME"] = "/usr/lib/jvm/java-8-openjdk-amd64"
    
    aws_access_key = getpass.getpass('Enter AWS Access Key: ')
    aws_secret_key = getpass.getpass('Enter AWS Secret Key: ')

    spark = SparkSession.builder \
        .appName("Lakehouse_Setup") \
        .config("spark.jars.packages", "org.apache.hadoop:hadoop-aws:3.3.4") \
        .config("spark.hadoop.fs.s3a.access.key", aws_access_key) \
        .config("spark.hadoop.fs.s3a.secret.key", aws_secret_key) \
        .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem") \
        .getOrCreate()
    
    return spark, aws_access_key, aws_secret_key