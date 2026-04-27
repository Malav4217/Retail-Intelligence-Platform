# Project Naming Conventions & Coding Standards
**Project:** Retail Intelligence Platform

## 1. General Principles
* **Clarity over Brevity:** Use `transaction_timestamp` instead of `ts`.
* **English Only:** All variables, comments, and documentation must be in English.
* **No Magic Numbers:** Use constants defined in `config.py` instead of hardcoded values.

## 2. Python & PySpark (PEP 8+)
* **Variables & Functions:** `snake_case` (e.g., `calculate_gross_margin()`)
* **Classes:** `PascalCase` (e.g., `DataTransformer`)
* **Constants:** `UPPER_SNAKE_CASE` (e.g., `TAX_RATE_MA`)
* **Modules/Files:** `snake_case.py` (e.g., `silver_transformation.py`)

## 3. Data Lakehouse Layers
To be used for folder names in OneLake and Table names in the Warehouse:
* **Bronze:** `bronze_[source]_[entity]` (e.g., `bronze_pos_transactions`)
* **Silver:** `silver_[entity]` (e.g., `silver_transactions`)
* **Gold:** `gold_[business_metric]` (e.g., `gold_inventory_velocity`)

## 4. SQL & Tables
* **Table Names:** Lowercase with underscores.
* **Column Names:** Lowercase with underscores.
* **Views:** Prefix with `vw_` (e.g., `vw_executive_summary`).

## 5. Documentation (Docstrings)
Every function must include a Google-style docstring:
```python
def transform_data(df):
    """
    Brief description of what the function does.

    Args:
        df (DataFrame): The input PySpark DataFrame.

    Returns:
        DataFrame: The transformed DataFrame.
    """