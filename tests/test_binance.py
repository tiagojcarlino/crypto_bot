from core.binance_client import BinanceClient

client = BinanceClient()

# Teste de par válido
try:
    klines = client.get_klines("BTCUSDT", "5m")
    print("[OK] Klines recebidos com sucesso.")
except Exception as e:
    print(f"[ERRO] Falha ao obter Klines: {e}")

# Teste de ordem fictícia (modo dry-run ou simulação recomendado)
try:
    response = client.place_order("BTCUSDT", "BUY", 0.0001)
    print("[OK] Ordem de compra simulada.", response)
except Exception as e:
    print(f"[ERRO] Falha ao simular ordem: {e}")
