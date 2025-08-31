import time
import logging
from datetime import datetime
from config import Config
from core.binance_client import BinanceClient
from core.strategy import Strategy
from core.notifications import send_whatsapp, send_email
from core.db_handler import log_event, log_trade

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class TradingBot:
    def __init__(self):
        self.client = BinanceClient()
        self.strategy = Strategy()
        self.config = Config()
        self.daily_profit = 0.0
        self.daily_loss = 0.0
        self.trades_today = 0
        log_event("INIT", "Bot de trading inicializado")

    def run(self):
        log_event("RUN", "Execução do bot iniciada")
        while True:
            try:
                pairs = self.client.get_tradable_pairs()
                for pair in pairs:
                    self.execute_trade_cycle(pair)
                time.sleep(60)  # Espera 1 minuto entre ciclos
            except Exception as e:
                logging.error(f"Erro no loop principal: {e}")
                log_event("ERROR", f"Loop principal falhou: {e}")
                time.sleep(10)

    def execute_trade_cycle(self, pair):
        try:
            market_data = self.client.get_klines(pair, self.config.TIMEFRAME)
            signal = self.strategy.generate_signal(market_data)
            if signal == "BUY":
                self.buy(pair)
            elif signal == "SELL":
                self.sell(pair)
        except Exception as e:
            logging.error(f"Erro ao processar par {pair}: {e}")
            log_event("ERROR", f"Erro ao processar {pair}: {e}")

    def buy(self, pair):
        try:
            qty = self.strategy.calculate_quantity()
            order = self.client.place_order(pair, "BUY", qty)
            log_trade(pair, "BUY", order['price'], qty)
            log_event("BUY", f"Compra executada {pair} @ {order['price']}")
            if self.config.ALERTS_ENABLED:
                send_whatsapp(f"Compra realizada: {pair} @ {order['price']}")
        except Exception as e:
            logging.error(f"Erro ao comprar {pair}: {e}")
            log_event("ERROR", f"Falha na compra {pair}: {e}")

    def sell(self, pair):
        try:
            qty = self.strategy.get_current_position(pair)
            order = self.client.place_order(pair, "SELL", qty)
            log_trade(pair, "SELL", order['price'], qty)
            log_event("SELL", f"Venda executada {pair} @ {order['price']}")
            if self.config.ALERTS_ENABLED:
                send_whatsapp(f"Venda realizada: {pair} @ {order['price']}")
        except Exception as e:
            logging.error(f"Erro ao vender {pair}: {e}")
            log_event("ERROR", f"Falha na venda {pair}: {e}")

if __name__ == "__main__":
    bot = TradingBot()
    bot.run()
