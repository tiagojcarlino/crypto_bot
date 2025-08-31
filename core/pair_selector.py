import requests
from config import Config

def get_top_pairs_from_coinranking(min_volume=100000000):
    headers = {
        "x-access-token": Config.COINRANKING_API_KEY
    }
    limit = Config.AUTO_SELECT_MAX_PAIRS
    url = f"https://api.coinranking.com/v2/coins?limit={limit}&orderBy=24hVolume"

    try:
        response = requests.get(url, headers=headers)
        data = response.json()

        if "data" not in data or "coins" not in data["data"]:
            return []

        coins = data["data"]["coins"]
        top_pairs = []

        for coin in coins:
            symbol = coin["symbol"]
            volume = float(coin["24hVolume"])
            if volume >= min_volume:
                pair = f"{symbol.upper()}USDT"
                top_pairs.append(pair)

        return top_pairs

    except Exception as e:
        print(f"Erro ao consultar CoinRanking: {e}")
        return []
