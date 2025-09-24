# Market Intelligence Data Pipeline

This repo implements a real-time Indian stock market intelligence system with production-grade practices.

## Features
- Scraping Twitter/X for stock market tweets (#nifty50, #sensex, #intraday, #banknifty)
- Config-driven architecture (YAML configs)
- Data cleaning, deduplication, and storage in Parquet
- Analysis via TF-IDF & embeddings to generate trading signals
- Memory-efficient visualization
- Error handling, structured logging, unit tests

## Repo Structure
```
market-intel-github-repo-3yr/
│── README.md
│── config/
│   └── config.yaml
│── data_collection/
│   └── collect.py
│── data_processing/
│   └── process.py
│── storage/
│   └── save.py
│── analysis/
│   └── analyze.py
│── utils/
│   ├── __init__.py
│   ├── logger.py
│   ├── helpers.py
│   └── exceptions.py
│── requirements.txt
│── scripts/
│   └── run_pipeline.sh
```

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Run pipeline: `bash scripts/run_pipeline.sh`
3. Outputs stored as Parquet in `storage/outputs/`.


```
