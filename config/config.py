"""
config.py
Project: Retail Intelligence Platform
Rules: Follows snake_case for variables and UPPER_SNAKE_CASE for constants.
"""

# ==========================================
# 1. LAKEHOUSE PATHS (Fabric OneLake)
# ==========================================
# These paths point to your Medallion layers
WORKSPACE_ID = "your_workspace_id"
LAKEHOUSE_ID = "your_lakehouse_id"

BASE_PATH = f"abfss://{WORKSPACE_ID}@onelake.dfs.fabric.microsoft.com/{LAKEHOUSE_ID}/Tables/"

BRONZE_LAYER_PATH = f"{BASE_PATH}bronze_pos_transactions"
SILVER_LAYER_PATH = f"{BASE_PATH}silver_pos_transactions"
GOLD_LAYER_PATH   = f"{BASE_PATH}gold_retail_analytics"
QUARANTINE_PATH   = f"{BASE_PATH}quarantine_error_logs"

# ==========================================
# 2. SCHEMA MAPPING (Raw to Silver)
# ==========================================
# This maps the "messy" CSV columns to professional names
POS_COLUMN_MAPPING = {
    "ID": "transaction_id",
    "Reg #": "register_id",
    "Date": "transaction_timestamp",
    "SKU": "product_sku",
    "Item": "product_name",
    "Tender": "payment_method",
    "Qty": "sale_quantity",
    "Price": "unit_price",
    "Sales Amt": "gross_revenue",
    "Profit": "gross_profit",
    "Margin%": "profit_margin_pct"
}

# ==========================================
# 3. DATA QUALITY EXPECTATIONS
# ==========================================
# Constants used by the "Circuit Breaker" (Great Expectations)
EXPECTED_PRICE_MIN = 0.01
EXPECTED_PRICE_MAX = 500.00
VALID_PAYMENT_METHODS = ["Cash", "Credit", "Debit", "EBT", "Check"]

# ==========================================
# 4. AUDIT METADATA COLUMNS
# ==========================================
# Standard metadata columns for the Bronze layer
METADATA_COLS = {
    "FILE_NAME": "_src_file_name",
    "INGESTED_AT": "_ingested_at_utc",
    "BATCH_ID": "_batch_id"
}