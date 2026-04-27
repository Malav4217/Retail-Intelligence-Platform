"""
schema_definition.py
Defines the explicit StructType for the Bronze Ingestion layer.
"""
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, IntegerType, TimestampType

# Explicit schema for the POS CSV exports
# Note: We use StringType for ID and SKU to preserve leading zeros
BRONZE_POS_SCHEMA = StructType([
    StructField("ID", StringType(), True),
    StructField("Reg #", IntegerType(), True),
    StructField("Date", DoubleType(), True), # Excel dates initially come in as Doubles
    StructField("SKU", StringType(), True),
    StructField("Item", StringType(), True),
    StructField("Tender", StringType(), True),
    StructField("Qty", IntegerType(), True),
    StructField("Price", DoubleType(), True),
    StructField("Discount", DoubleType(), True),
    StructField("Tax 1", DoubleType(), True),
    StructField("Tax 2", DoubleType(), True),
    StructField("Tax 3", DoubleType(), True),
    StructField("Sales Amt", DoubleType(), True),
    StructField("Profit", DoubleType(), True),
    StructField("Margin%", StringType(), True) # Often contains '%' symbol in raw data
])