# Medallion Pipeline — End to End

Shows the full data flow from raw POS Excel files through Bronze, Silver, and Gold layers to the Power BI dashboard, including the Data Factory orchestration trigger and archive/cleanup steps.

```mermaid
flowchart TD
    A([POS Excel exports\n.xls / .xlsx — 8+ years\n~676K raw records])
    A -->|File-drop trigger\nFabric Data Factory| B
    subgraph BRONZE ["Bronze Layer — Raw Ingestion"]
        B[01_bronze_layer\nIdempotent load · header sanitize\n_source_path tracking · dropna]
        C[01_bronze_recursive_ingestion\nNested folder traversal\nbronze_details_transactions\nbronze_tran_transactions]
    end
    BRONZE -->|_ingested_at watermark| SILVER
    subgraph SILVER ["Silver Layer — Validation & Hierarchy"]
        D[02_silver_layer\nForward-fill Window · Smart Revenue Rule\nIncremental watermark · Quality gate\nAuto date dimension · 351,275 rows promoted]
    end
    SILVER -->|Full recalculation| GOLD
    subgraph GOLD ["Gold Layer — Analytics & Aggregates"]
        E[03_gold_layer\nMonthly P&L · Product heroes\nDaily heatmap · Market basket · Basket health]
    end
    GOLD --> F([Power BI\nDirect Lake mode\nSub-second queries])
    BRONZE -->|Binary copy| G([Archive\nFiles/Bronze/Archive])
    BRONZE -->|Wildcard purge| H([Landing zone cleared\nFiles/Bronze/Landing])
```
