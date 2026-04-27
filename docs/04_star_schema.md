# Star Schema — Semantic Model

The formal Star Schema powering the Power BI Direct Lake semantic model, showing fact and dimension table relationships with cardinality.

```mermaid
erDiagram
    silver_details_transactions {
        string transaction_id FK
        timestamp transaction_timestamp
        string product_name
        int quantity
        decimal unit_price
        decimal gross_revenue
        decimal gross_profit
        int fiscal_year
    }
    silver_tran_summary {
        string transaction_id PK
        int register_id
        decimal total_basket_value
        int items_in_basket
        string payment_method
        int fiscal_year
    }
    silver_date_dimension {
        date calendar_date PK
        int year
        string month_name
        string day_of_week
    }
    gold_product_performance {
        string product_name PK
        int total_units_sold
        decimal total_revenue
        decimal total_profit
        decimal avg_retail_price
    }
    gold_monthly_pnl {
        int fiscal_year PK
        int fiscal_month PK
        int transaction_count
        decimal total_net_revenue
        decimal profit_margin_pct
    }
    silver_tran_summary ||--o{ silver_details_transactions : "1 header to many line-items"
    silver_date_dimension ||--o{ silver_details_transactions : "1 date to many transactions"
    gold_product_performance ||--o{ silver_details_transactions : "1 product to many sales"
```
