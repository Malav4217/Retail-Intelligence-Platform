# Delta Table Schema Registry

All 11 Delta tables across the three layers, showing which Bronze tables feed which Silver tables, and which Silver tables power which Gold aggregates.

```mermaid
flowchart LR
    subgraph BRONZE ["Bronze"]
        B1[bronze_details_transactions\nRaw line-items · _source_path\noriginal_row_index]
        B2[bronze_tran_transactions\nRaw headers · _ingested_at\ndata_year]
    end
    subgraph SILVER ["Silver"]
        S1[silver_details_transactions\nFACT TABLE · 351,275 rows\ntransaction_id · product_name\ngross_revenue · gross_profit]
        S2[silver_tran_summary\nDIMENSION\ntransaction_id · basket_value\nitems_in_basket · payment_method]
        S3[silver_date_dimension\nAuto-generated\ncalendar_date · year\nmonth_name · day_of_week]
        S4[quarantine_details_transactions\nFailed quality gate\nnull transaction_id or name]
    end
    subgraph GOLD ["Gold"]
        G1[gold_monthly_pnl\nfiscal_year · fiscal_month\nnet_revenue · profit_margin_pct]
        G2[gold_product_performance\nproduct_name · total_profit\nunits_sold · avg_retail_price]
        G3[gold_daily_sales\nday_of_week · txn_volume\ntotal_revenue]
        G4[gold_basket_analysis\nproduct_a · product_b\nassociation_count]
        G5[gold_basket_health\nfiscal_year · avg_items\navg_basket_value]
    end
    B1 -->|Forward-fill Window| S1
    B1 -->|Failed gate| S4
    B2 -->|Standardize & dedup| S2
    S1 --> S3
    S1 --> G1
    S1 --> G2
    S1 --> G3
    S1 --> G4
    S2 --> G5
```
