import sqlite3
from datetime import datetime, timedelta
from config import Config

def get_connection():
    return sqlite3.connect("logs/bot.db")

def registrar_trade_resultado(par, resultado):
    # resultado: "gain" ou "loss"
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS resultado_trades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            par TEXT,
            resultado TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    cursor.execute("INSERT INTO resultado_trades (par, resultado) VALUES (?, ?)", (par, resultado))
    conn.commit()
    conn.close()

def registrar_bloqueio(par):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bloqueios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            par TEXT,
            bloqueado_em DATETIME
        )
    """)
    cursor.execute("INSERT INTO bloqueios (par, bloqueado_em) VALUES (?, ?)", (par, datetime.now()))
    conn.commit()
    conn.close()

def ativo_bloqueado(par):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bloqueios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            par TEXT,
            bloqueado_em DATETIME
        )
    """)
    cursor.execute("SELECT bloqueado_em FROM bloqueios WHERE par = ? ORDER BY bloqueado_em DESC LIMIT 1", (par,))
    row = cursor.fetchone()
    conn.close()
    if row:
        bloqueado_em = datetime.fromisoformat(row[0])
        desbloqueia_em = bloqueado_em + timedelta(minutes=Config.TEMPO_BLOQUEIO_MIN)
        return datetime.now() < desbloqueia_em
    return False

def contar_perdas_recentes(par, limite=5):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT resultado FROM resultado_trades
        WHERE par = ?
        ORDER BY timestamp DESC
        LIMIT ?
    """, (par, limite))
    rows = cursor.fetchall()
    conn.close()
    return sum(1 for r in rows if r[0] == "loss")
