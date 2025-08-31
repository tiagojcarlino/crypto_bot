from core.db_handler import log_event, log_trade, log_config_change

try:
    log_event("INFO", "Teste de evento de log.")
    log_trade("BTCUSDT", "BUY", 30000, 0.001)
    log_config_change("ROI_DIARIO", "5", "6")
    print("[OK] Logs gravados com sucesso no banco de dados.")
except Exception as e:
    print(f"[ERRO] Falha ao gravar logs: {e}")
