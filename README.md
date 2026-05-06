# 🦎 Crypto ETL Pipeline

An end-to-end ETL pipeline that extracts live cryptocurrency data from the CoinGecko API, transforms it, and loads it into a PostgreSQL database.

## 🚀 Features
- Extracts top 30 cryptocurrencies by market cap
- Transforms and cleans raw API data
- Loads into PostgreSQL database
- Automated pipeline with a single command

## 🛠️ Tech Stack
- **Python** — Core language
- **CoinGecko API** — Live crypto data
- **PostgreSQL** — Database storage
- **SQLAlchemy** — Database connection
- **Pandas** — Data transformation
- **dotenv** — Secure API key management

## 📁 Project Structure
```
etl_project/
├── extract.py       # Fetches data from CoinGecko API
├── transform.py     # Cleans and structures raw data
├── load.py          # Loads data into PostgreSQL
├── pipeline.py      # Runs the full ETL pipeline
├── requirements.txt # Project dependencies
└── .env             # API keys (not included)
```

## ⚙️ Setup Instructions

1. Clone the repository
   git clone https://github.com/gtshivam1/crypto-etl-pipeline.git

2. Create virtual environment
   python -m venv .venv
   .venv\Scripts\activate

3. Install dependencies
   pip install -r requirements.txt

4. Create .env file
   API_KEY=your_coingecko_api_key
   DB_URL=postgresql://postgres:yourpassword@localhost/crypto_db

5. Create PostgreSQL database
   CREATE DATABASE crypto_db;

6. Run the pipeline
   python pipeline.py

## 📊 Database Schema
| Column | Type | Description |
|--------|------|-------------|
| id | SERIAL | Primary key |
| coin_id | VARCHAR | Coin identifier |
| name | VARCHAR | Coin name |
| symbol | VARCHAR | Coin symbol |
| current_price | FLOAT | Price in USD |
| market_cap | BIGINT | Market cap in USD |
| total_volume | BIGINT | 24h trading volume |
| price_change_24h | FLOAT | 24h price change % |
| last_updated | TIMESTAMP | Record timestamp |