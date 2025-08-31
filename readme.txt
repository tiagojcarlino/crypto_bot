# 🤖 CryptoBot v082025.01

Bot de Day Trade para criptomoedas operando com estratégia baseada em indicadores técnicos (SMA, RSI, MACD), controle de ROI diário, notificações por e-mail/WhatsApp, dashboard de monitoramento e painel administrativo web.

## 🚀 Funcionalidades
- Operações automáticas com stop loss e stop gain
- Estratégias: SMA, RSI, MACD, variação de 24h e 10 dias
- Seleção automática de criptoativos com potencial de valorização
- Meta diária de ROI com encerramento ou reinício
- Backup automático e registros no SQLite
- Dashboard web com análise e histórico de operações
- Painel web para editar parâmetros em tempo real
- Notificações por WhatsApp (Twilio) e e-mail

## 📁 Estrutura do Projeto
```
CryptoBot/
├── main.py
├── .env.example
├── config.py
├── requirements.txt
├── create_zip.py
├── core/
│   ├── binance_client.py
│   ├── strategy.py
│   ├── notifications.py
│   ├── coinranking_api.py
│   ├── backup.py
│   └── db_handler.py
├── dashboard/
│   ├── app.py
│   ├── templates/
│   │   ├── index.html
│   │   └── config.html
│   └── static/
│       ├── style.css
│       └── script.js
├── tests/
│   ├── test_binance.py
│   ├── test_strategy.py
│   └── test_database.py
└── logs/
    ├── bot.log
    ├── trades.csv
    └── bot.db
```

## ⚙️ Como usar (Windows 11)

### 1. Clonar o projeto
```
git clone https://github.com/seuusuario/cryptobot.git
cd cryptobot
```

### 2. Criar o arquivo `.env`
Copie e edite o arquivo `.env.example` com suas chaves e preferências:
```
cp .env.example .env
```

### 3. Instalar dependências
```
pip install -r requirements.txt
```

### 4. Executar o bot
```
python main.py
```

### 5. Acessar o dashboard (painel web)
```
http://localhost:5000/
```

## ✅ Scripts de Testes
```
python tests/test_binance.py
python tests/test_strategy.py
python tests/test_database.py
```

## 🔐 Painel Admin
- Acesso: `/config`
- Usuário/senha definidos em `.env` (PANEL_USER / PANEL_PASS)

## 📦 Backup
- O banco de dados (`bot.db`) é salvo na pasta `logs/`
- Backups automáticos são salvos em `backups/`

## 📊 Dashboard
- ROI diário
- Histórico de trades
- Gráficos e filtros (via JS + SQLite)

---

## 🛠 Requisitos
- Python 3.10+
- Conta na Binance (API)
- Conta Twilio (WhatsApp)
- Conta Google (SMTP)
- Ambiente Windows 11 ou Ubuntu 22.04

## 📝 Changelog (última versão)
- Integração com CoinRanking API
- Painel administrativo
- Registro de alterações de parâmetros
- Novos parâmetros de margem e reinício de operação
- Scripts de testes automáticos
- Setup `.exe` em andamento

---

Desenvolvido com ❤️ para automação financeira segura.
