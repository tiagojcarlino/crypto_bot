from core.strategy import generate_signal, calculate_quantity

# Simulação de preços (lista de 100 candles fictícios)
prices = [30000 + i for i in range(100)]
signal = generate_signal(prices)
print(f"[SINAL] Resultado da estratégia SMA: {signal}")

# Simulação de capital disponível
capital = 100.00
price = 32000
quantity = calculate_quantity(capital, price)
print(f"[CÁLCULO] Quantidade calculada para ${capital} a ${price} = {quantity:.6f} BTC")
