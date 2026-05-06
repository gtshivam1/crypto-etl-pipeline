import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")

def extract_crypto():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 30,
        "page": 1,
        "x_cg_demo_api_key": API_KEY
    }
    response = requests.get(url, params=params)
    return response.json()

if __name__ == "__main__":
    data = extract_crypto()
    for coin in data:
        print(f"{coin['name']}: ${coin['current_price']}")