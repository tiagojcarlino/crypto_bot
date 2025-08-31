import requests
import logging

COINRANKING_API_URL = "https://api.coinranking.com/v2/coins"

# Você pode setar uma chave da Coinranking se tiver
API_HEADERS = {
    "x-access-token": "SUA_CHAVE_COINRANKING"
}

def get_top_cryptos(limit=10):
    try:
        response = requests.get(COINRANKING_API_URL + f"?limit={limit}", headers=API_HEADERS)
        data = response.json()

        coins = data["data"]["coins"]
        ranked = []

        for coin in coins:
            ranked.append({
                "symbol": coin["symbol"] + "USDT",
                "name": coin["name"],
                "change_24h": float(coin["change"]),
                "price": float(coin["price"])
            })

        return ranked
    except Exception as e:
        logging.error(f"Erro ao buscar dados do CoinRanking: {e}")
        return []
