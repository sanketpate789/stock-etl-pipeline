# Stock Market ETL Pipeline

A production-grade ETL pipeline that extracts real-time stock market data 
from Alpha Vantage API, transforms it using Pandas, and loads it into PostgreSQL.

## Tech Stack
- Python 3.13
- Pandas
- PostgreSQL
- psycopg2
- Alpha Vantage API

## Pipeline Architecture
Extract → Transform → Load

- **Extract**: Fetches daily OHLCV data from Alpha Vantage API and saves raw JSON
- **Transform**: Cleans nested JSON, fixes data types, flattens structure using Pandas
- **Load**: Loads cleaned data into PostgreSQL with upsert to prevent duplicates

## Project Structure
etl_pipeline/
├── Extract/fetch_data.py      # API extraction
├── transform/clean_data.py    # Data transformation
├── load/load_to_db.py         # PostgreSQL loading
├── data/raw/                  # Raw JSON files
├── data/processed/            # Cleaned CSV files
├── main.py                    # Pipeline orchestrator
├── config.py                  # Configuration
└── requirements.txt           # Dependencies

## Setup Instructions
1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate: `venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Create `.env` file with your credentials
6. Run pipeline: `python main.py`

## Key Features
- Incremental loading — only inserts new trading days
- Upsert logic — prevents duplicate data
- Exception handling — graceful failure with meaningful errors
- Modular design — each phase is independently testable

## Database Schema
```sql
CREATE TABLE stock_prices (
    id          SERIAL PRIMARY KEY,
    date        DATE NOT NULL,
    open        NUMERIC(10, 4),
    high        NUMERIC(10, 4),
    low         NUMERIC(10, 4),
    close       NUMERIC(10, 4),
    volume      BIGINT,
    symbol      VARCHAR(10) NOT NULL,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Sample Output
```
==================================================
  ETL PIPELINE STARTED FOR MSFT
==================================================
STEP 1: EXTRACTING...
STEP 2: TRANSFORMING...
STEP 3: LOADING...
==================================================
  PIPELINE COMPLETE FOR MSFT
==================================================
```