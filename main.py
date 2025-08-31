import subprocess
# ... Resto do código original omitido para foco

class CryptoBot:
    def iniciar_dashboard(self):
        try:
            subprocess.Popen(["python", "web/app.py"])
            print("Dashboard iniciado em http://localhost:5000/dashboard")
        except Exception as e:
            print(f"Falha ao iniciar dashboard: {e}")

    def run(self):
        self.iniciar_dashboard()
        # ... Continua execução do bot normalmente
