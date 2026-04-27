# Data Factory Orchestration Flow

The automated execution sequence triggered on every file drop — Bronze to Silver to Gold notebooks, followed by binary archival and landing zone cleanup.

```mermaid
flowchart TD
    T([File-drop trigger\nFiles/Bronze/Landing])
    T --> B
    B[Execute Bronze notebook\nIdempotent ingest · sanitize · dropna]
    B --> S
    S[Execute Silver notebook\nIncremental watermark · window fill\nSmart Revenue Rule · quality gate]
    S --> G
    G[Execute Gold notebook\nFull recalculation · overwrite strategy\nAll 5 Gold tables refreshed]
    G --> AR
    G --> DL
    AR[Copy to Archive\nBinary mode — preserves .xls/.xlsx\nFiles/Bronze/Archive]
    DL[Delete landing files\nWildcard star · recursive purge\nDirectory structure preserved]
    AR --> PBI
    DL --> PBI
    PBI([Power BI Direct Lake\nDashboard auto-synced\nNo manual refresh needed])
```
