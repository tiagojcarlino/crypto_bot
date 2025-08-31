import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # === API Binance ===
    API_KEY = os.getenv("API_KEY")
    API_SECRET = os.getenv("API_SECRET")

    # === Auto seleção de pares ===
    AUTO_SELECT_PAIRS = os.getenv("AUTO_SELECT_PAIRS", "false").lower() == "true"
    PAIRS_SOURCE = os.getenv("PAIRS_SOURCE", "MANUAL").upper()
    COINRANKING_API_KEY = os.getenv("COINRANKING_API_KEY")

    # === Operações ===
    PAIRS = os.getenv("PAIRS", "BTCUSDT").split(",")
    QUANTITY = float(os.getenv("QUANTITY", 0.001))
    TIMEFRAME = os.getenv("TIMEFRAME", "5m")

    # === Estratégia ===
    STOP_LOSS = float(os.getenv("STOP_LOSS", -2.0))
    TAKE_PROFIT = float(os.getenv("TAKE_PROFIT", 3.0))
    STOP_LOSS_MARGIN = float(os.getenv("STOP_LOSS_MARGIN", 0.75))
    STOP_GAIN_MARGIN = float(os.getenv("STOP_GAIN_MARGIN", 0.25))
    STOP_LOSS_PERC = float(os.getenv("STOP_LOSS_PERC", 2.0))
    STOP_GAIN_PERC = float(os.getenv("STOP_GAIN_PERC", 3.0))
    TAKE_PROFIT_TRAIL = float(os.getenv("TAKE_PROFIT_TRAIL", 1.5))

    SMA_SHORT = int(os.getenv("SMA_SHORT", 7))
    SMA_LONG = int(os.getenv("SMA_LONG", 25))
    RSI_PERIOD = int(os.getenv("RSI_PERIOD", 14))
    RSI_OVERBOUGHT = int(os.getenv("RSI_OVERBOUGHT", 70))
    RSI_OVERSOLD = int(os.getenv("RSI_OVERSOLD", 30))
    MACD_FAST = int(os.getenv("MACD_FAST", 8))
    MACD_SLOW = int(os.getenv("MACD_SLOW", 21))
    MACD_SIGNAL = int(os.getenv("MACD_SIGNAL", 5))

    # === Limites de operação ===
    APORTE_DIARIO = float(os.getenv("APORTE_DIARIO", 100.0))
    USO_APORTE_PERC = float(os.getenv("USO_APORTE_PERC", 10.0))
    LIMITE_ATIVOS_DIARIOS = int(os.getenv("LIMITE_ATIVOS_DIARIOS", 10))
    ROI_DIARIO = float(os.getenv("ROI_DIARIO", 5.0))
    REINICIAR_APOS_ROI = os.getenv("REINICIAR_APOS_ROI", "false").lower() == "true"
    MAX_PERDA_APOS_REINICIO = float(os.getenv("MAX_PERDA_APOS_REINICIO", 1.5))
    MAX_TRADE_VALUE_USD = float(os.getenv("MAX_TRADE_VALUE_USD", 50.0))
    MIN_BALANCE_USD = float(os.getenv("MIN_BALANCE_USD", 20.0))
    VOLUME_FILTER_MIN = float(os.getenv("VOLUME_FILTER_MIN", 100000.0))

    # === Encerramento automático ===
    CLOSE_HOUR = os.getenv("CLOSE_HOUR", "23:50")
    CLOSE_MARGIN_MINUTES = int(os.getenv("CLOSE_MARGIN_MINUTES", 10))
    TRADING_HOURS = os.getenv("TRADING_HOURS", "09:00-23:30")
    CONFIRMATION_DELAY = int(os.getenv("CONFIRMATION_DELAY", 3))

    # === Alertas ===
    ALERTS_ENABLED = os.getenv("ALERTS_ENABLED", "true").lower() == "true"
    ENABLE_EMAIL_ALERTS = os.getenv("ENABLE_EMAIL_ALERTS", "true").lower() == "true"
    ENABLE_WHATSAPP_ALERTS = os.getenv("ENABLE_WHATSAPP_ALERTS", "true").lower() == "true"

    # === E-mail ===
    SMTP_SERVER = os.getenv("SMTP_SERVER")
    SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
    EMAIL_USER = os.getenv("EMAIL_USER")
    EMAIL_PASS = os.getenv("EMAIL_PASS")
    EMAIL_TO = os.getenv("EMAIL_TO")

    # === WhatsApp ===
    TWILIO_SID = os.getenv("TWILIO_SID")
    TWILIO_TOKEN = os.getenv("TWILIO_TOKEN")
    TWILIO_WHATSAPP = os.getenv("TWILIO_WHATSAPP")
    WHATSAPP_TO = os.getenv("WHATSAPP_TO")

    # === Painel Web ===
    WEB_ADMIN_USER = os.getenv("WEB_ADMIN_USER", "admin")
    WEB_ADMIN_PASS = os.getenv("WEB_ADMIN_PASS", "senha123")

    AUTO_SELECT_MAX_PAIRS = int(os.getenv("AUTO_SELECT_MAX_PAIRS", 10))

    # === Bloqueio de ativos com prejuízo consecutivo ===
    ATIVO_BLOQUEIO_PERDA = os.getenv("ATIVO_BLOQUEIO_PERDA", "false").lower() == "true"
    LIMITE_PERDAS_ATIVO = int(os.getenv("LIMITE_PERDAS_ATIVO", 5))
    TEMPO_BLOQUEIO_MIN = int(os.getenv("TEMPO_BLOQUEIO_MIN", 1440))
