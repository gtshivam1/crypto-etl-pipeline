from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

load_dotenv()
DB_URL = os.getenv("DB_URL")

engine = create_engine(DB_URL)

def load_crypto(records):
    with engine.connect() as conn:
        for record in records:
            conn.execute(text("""
                INSERT INTO crypto_data (coin_id, name, symbol, current_price, market_cap, total_volume, price_change_24h, last_updated)
                VALUES (:coin_id, :name, :symbol, :current_price, :market_cap, :total_volume, :price_change_24h, :last_updated)
            """), record)
        conn.commit()