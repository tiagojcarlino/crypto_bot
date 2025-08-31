from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import os
from functools import wraps
from config import Config
from db_handler import log_config_change

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Recomendado gerar com segurança

DB_PATH = os.path.join("logs", "bot.db")

# Decorador para proteger rotas
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "logged_in" not in session:
            flash("Faça login para continuar.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        pwd = request.form["password"]
        if user == Config.WEB_ADMIN_USER and pwd == Config.WEB_ADMIN_PASS:
            session["logged_in"] = True
            flash("Login realizado com sucesso!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Credenciais inválidas.", "danger")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("Logout efetuado.", "info")
    return redirect(url_for("login"))

@app.route("/")
@login_required
def dashboard():
    conn = sqlite3.connect(DB_PATH)
    trades = conn.execute("SELECT * FROM trades ORDER BY timestamp DESC LIMIT 20").fetchall()
    roi = calcular_roi(conn)
    conn.close()
    return render_template("dashboard.html", trades=trades, roi=roi)

def calcular_roi(conn):
    trades = conn.execute("SELECT action, price, quantity FROM trades ORDER BY timestamp").fetchall()
    profit = 0
    capital = 0
    for action, price, qty in trades:
        if action == "BUY":
            capital -= price * qty
        elif action == "SELL":
            capital += price * qty
    roi = (capital / abs(capital - profit) * 100) if capital else 0
    return round(roi, 2)

@app.route("/settings", methods=["GET", "POST"])
@login_required
def settings():
    if request.method == "POST":
        changes = dict(request.form)
        for key, value in changes.items():
            os.environ[key] = value
        log_config_change(changes)
        flash("Configurações atualizadas!", "success")
        return redirect(url_for("settings"))
    current_config = {key: os.getenv(key) for key in os.environ.keys()}
    return render_template("settings.html", config=current_config)

@app.route("/history")
@login_required
def history():
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute("SELECT * FROM config_changes ORDER BY timestamp DESC LIMIT 100").fetchall()
    conn.close()
    return render_template("history.html", changes=rows)
