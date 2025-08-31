import numpy as np
from config import Config

class Strategy:
    def __init__(self):
        self.config = Config()

    def generate_signal(self, candles):
        closes = np.array([c['close'] for c in candles])

        if len(closes) < self.config.SMA_LONG:
            return "HOLD"

        sma_short = np.mean(closes[-self.config.SMA_SHORT:])
        sma_long = np.mean(closes[-self.config.SMA_LONG:])

        if sma_short > sma_long:
            return "BUY"
        elif sma_short < sma_long:
            return "SELL"
        return "HOLD"

    def calculate_quantity(self):
        return self.config.QUANTITY

    def get_current_position(self, pair):
        return self.config.QUANTITY  # Simples. Em produção, conectar com carteira/posição real
