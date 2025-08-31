
@echo off
echo === Instalando dependencias ===
cd\
cd C:\CryptoBot\

python -m venv venv
call venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt

echo === Iniciando painel web ===
cd dashboard
python app.py
pause
