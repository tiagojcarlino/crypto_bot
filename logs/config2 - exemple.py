import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    API_KEY = os.getenv("API_KEY")
    API_SECRET = os.getenv("API_SECRET")

    PAIRS = os.getenv("PAIRS", "BTCUSDT").split(",")
    QUANTITY = float(os.getenv("QUANTITY", 0.001))
    TIMEFRAME = os.getenv("TIMEFRAME", "5m")

    STOP_LOSS = float(os.getenv("STOP_LOSS", -2.0))
    STOP_GAIN = float(os.getenv("STOP_GAIN", 3.0))
    STOP_LOSS_MARGIN = float(os.getenv("STOP_LOSS_MARGIN", 0.75))
    STOP_GAIN_MARGIN = float(os.getenv("STOP_GAIN_MARGIN", 0.25))
    STOP_LOSS_PERC = float(os.getenv("STOP_LOSS_PERC", 2.0))
    STOP_GAIN_PERC = float(os.getenv("STOP_GAIN_PERC", 3.0))

    SMA_SHORT = int(os.getenv("SMA_SHORT", 7))
    SMA_LONG = int(os.getenv("SMA_LONG", 25))
    RSI_PERIOD = int(os.getenv("RSI_PERIOD", 14))
    RSI_OVERBOUGHT = int(os.getenv("RSI_OVERBOUGHT", 70))
    RSI_OVERSOLD = int(os.getenv("RSI_OVERSOLD", 30))
    MACD_FAST = int(os.getenv("MACD_FAST", 8))
    MACD_SLOW = int(os.getenv("MACD_SLOW", 21))
    MACD_SIGNAL = int(os.getenv("MACD_SIGNAL", 5))

    APORT_DIARIO = float(os.getenv("APORTE_DIARIO", 100.0))
    USO_APORTE_PERC = float(os.getenv("USO_APORTE_PERC", 10.0))
    LIMITE_ATIVOS_DIARIOS = int(os.getenv("LIMITE_ATIVOS_DIARIOS", 5))
    ROI_DIARIO = float(os.getenv("ROI_DIARIO", 5.0))
    REINICIAR_APOS_ROI = os.getenv("REINICIAR_APOS_ROI", "true").lower() == "true"
    MAX_PERDA_APOS_REINICIO = float(os.getenv("MAX_PERDA_APOS_REINICIO", 1.5))

    ALERTS_ENABLED = os.getenv("ALERTS_ENABLED", "true").lower() == "true"

    SMTP_SERVER = os.getenv("SMTP_SERVER")
    SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
    EMAIL_USER = os.getenv("EMAIL_USER")
    EMAIL_PASS = os.getenv("EMAIL_PASS")
    EMAIL_TO = os.getenv("EMAIL_TO")

    TWILIO_SID = os.getenv("TWILIO_SID")
    TWILIO_TOKEN = os.getenv("TWILIO_TOKEN")
    TWILIO_WHATSAPP = os.getenv("TWILIO_WHATSAPP")
    WHATSAPP_TO = os.getenv("WHATSAPP_TO")

    PANEL_USER = os.getenv("PANEL_USER", "admin")
    PANEL_PASS = os.getenv("PANEL_PASS", "1234")
