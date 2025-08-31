import os
import time
import logging
from binance.client import Client
from binance.enums import SIDE_BUY, SIDE_SELL, ORDER_TYPE_MARKET
from config import Config

class BinanceClient:
    def __init__(self):
        self.client = Client(api_key=Config.API_KEY, api_secret=Config.API_SECRET)

    def get_tradable_pairs(self):
        return Config.PAIRS

    def get_klines(self, symbol, interval):
        try:
            klines = self.client.get_klines(symbol=symbol, interval=interval, limit=100)
            return [{
                'time': k[0],
                'open': float(k[1]),
                'high': float(k[2]),
                'low': float(k[3]),
                'close': float(k[4]),
                'volume': float(k[5])
            } for k in klines]
        except Exception as e:
            logging.error(f"Erro ao obter dados de mercado para {symbol}: {e}")
            return []

    def place_order(self, symbol, side, quantity):
        try:
            order = self.client.create_order(
                symbol=symbol,
                side=SIDE_BUY if side == "BUY" else SIDE_SELL,
                type=ORDER_TYPE_MARKET,
                quantity=quantity
            )
            return {
                "price": order["fills"][0]["price"],
                "status": order["status"]
            }
        except Exception as e:
            logging.error(f"Erro ao enviar ordem {side} para {symbol}: {e}")
            return {"price": 0.0, "status": "FAILED"}

    def get_balance(self, asset="USDT"):
        try:
            balance = self.client.get_asset_balance(asset=asset)
            return float(balance['free'])
        except Exception as e:
            logging.error(f"Erro ao consultar saldo de {asset}: {e}")
            return 0.0
