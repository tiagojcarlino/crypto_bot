import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # === API Binance ===
    API_KEY = os.getenv("API_KEY")  # Chave da API da Binance
    API_SECRET = os.getenv("API_SECRET")  # Segredo da API da Binance

    # === Operações ===
    PAIRS = os.getenv("PAIRS", "BTCUSDT").split(",")  # Pares de criptoativos
    QUANTITY = float(os.getenv("QUANTITY", 0.001))  # Quantidade por ordem
    TIMEFRAME = os.getenv("TIMEFRAME", "5m")  # Intervalo dos candles

    # === Estratégia ===
    STOP_LOSS = float(os.getenv("STOP_LOSS", -2))  # Stop loss %
    TAKE_PROFIT = float(os.getenv("TAKE_PROFIT", 3.0))  # Take profit %
    STOP_LOSS_MARGIN = float(os.getenv("STOP_LOSS_MARGIN", 0.75))  # Margem para ajustar stop loss
    STOP_GAIN_MARGIN = float(os.getenv("STOP_GAIN_MARGIN", 0.25))  # Margem para ajustar take profit
    STOP_LOSS_PERC = float(os.getenv("STOP_LOSS_PERC", 2.0))  # Valor auxiliar de stop loss
    STOP_GAIN_PERC = float(os.getenv("STOP_GAIN_PERC", 3.0))  # Valor auxiliar de take profit

    SMA_SHORT = int(os.getenv("SMA_SHORT", 7))  # Média móvel curta
    SMA_LONG = int(os.getenv("SMA_LONG", 25))  # Média móvel longa
    RSI_PERIOD = int(os.getenv("RSI_PERIOD", 14))  # Período RSI
    RSI_OVERBOUGHT = int(os.getenv("RSI_OVERBOUGHT", 70))  # RSI sobrecomprado
    RSI_OVERSOLD = int(os.getenv("RSI_OVERSOLD", 30))  # RSI sobrevendido
    MACD_FAST = int(os.getenv("MACD_FAST", 8))  # MACD rápido
    MACD_SLOW = int(os.getenv("MACD_SLOW", 21))  # MACD lento
    MACD_SIGNAL = int(os.getenv("MACD_SIGNAL", 5))  # MACD sinal

    # === Limites de operação ===
    APORTE_DIARIO = float(os.getenv("APORTE_DIARIO", 100.0))  # Valor diário para operar
    USO_APORTE_PERC = float(os.getenv("USO_APORTE_PERC", 10.0))  # Percentual usado por operação
    LIMITE_ATIVOS_DIARIOS = int(os.getenv("LIMITE_ATIVOS_DIARIOS", 10))  # Limite de ativos por dia
    ROI_DIARIO = float(os.getenv("ROI_DIARIO", 5.0))  # Meta diária de lucro
    REINICIAR_APOS_ROI = os.getenv("REINICIAR_APOS_ROI", "false").lower() == "true"  # Reinicia ao atingir ROI?
    MAX_PERDA_APOS_REINICIO = float(os.getenv("MAX_PERDA_APOS_REINICIO", 1.5))  # Perda máxima após ROI

    # === Encerramento automático ===
    CLOSE_HOUR = os.getenv("CLOSE_HOUR", "23:50")  # Hora de encerramento automático
    CLOSE_MARGIN_MINUTES = int(os.getenv("CLOSE_MARGIN_MINUTES", 10))  # Margem de minutos antes do fechamento

    # === Alertas ===
    ALERTS_ENABLED = os.getenv("ALERTS_ENABLED", "true").lower() == "true"  # Ativar envio de alertas

    # === E-mail ===
    SMTP_SERVER = os.getenv("SMTP_SERVER")
    SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
    EMAIL_USER = os.getenv("EMAIL_USER")
    EMAIL_PASS = os.getenv("EMAIL_PASS")
    EMAIL_TO = os.getenv("EMAIL_TO")

    # === WhatsApp (Twilio) ===
    TWILIO_SID = os.getenv("TWILIO_SID")
    TWILIO_TOKEN = os.getenv("TWILIO_TOKEN")
    TWILIO_WHATSAPP = os.getenv("TWILIO_WHATSAPP")
    WHATSAPP_TO = os.getenv("WHATSAPP_TO")

    # === Painel Web ===
    PANEL_USER = os.getenv("PANEL_USER", "admin")
    PANEL_PASS = os.getenv("PANEL_PASS", "@123mudar")
