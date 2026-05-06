from datetime import datetime

def transform_crypto(raw_data):
    transformed = []
    for coin in raw_data:
        transformed.append({
            "coin_id":             coin["id"],
            "name":                coin["name"],
            "symbol":              coin["symbol"].upper(),
            "current_price":       coin["current_price"],
            "market_cap":          coin["market_cap"],
            "total_volume":        coin["total_volume"],
            "price_change_24h":    coin["price_change_percentage_24h"],
            "last_updated":        datetime.utcnow()
        })
    return transformed

if __name__ == "__main__":
    from extract import extract_crypto
    raw = extract_crypto()
    clean = transform_crypto(raw)
    for coin in clean:
        print(coin)