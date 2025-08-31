from flask import Flask, render_template, send_file
import sqlite3
from datetime import datetime
from collections import defaultdict
import csv
from fpdf import FPDF
import io

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('logs/bot.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    return "<h1>CryptoBot - Painel Web</h1><p><a href='/dashboard'>Ver Desempenho</a></p>"

@app.route('/dashboard')
def dashboard():
    conn = get_db_connection()
    trades = conn.execute('SELECT * FROM trades ORDER BY timestamp DESC LIMIT 30').fetchall()

    total_trades = len(trades)
    lucro_total = sum([t['lucro'] for t in trades if t['lucro'] > 0])
    perda_total = sum([t['lucro'] for t in trades if t['lucro'] < 0])
    roi_diario = 0
    ultimos_trades = []

    por_data = defaultdict(float)
    for t in trades:
        data_str = t['timestamp'].split(' ')[0]
        por_data[data_str] += t['lucro']
        ultimos_trades.append({
            'symbol': t['symbol'],
            'tipo': t['tipo'],
            'preco': round(t['preco'], 2),
            'quantidade': t['quantidade'],
            'resultado': round(t['lucro'], 2),
            'data': t['timestamp']
        })

    datas = list(por_data.keys())[::-1]
    rois = [round((por_data[d] / 1000) * 100, 2) for d in datas]

    if rois:
        roi_diario = round(sum(rois) / len(rois), 2)

    conn.close()
    return render_template("dashboard.html",
                           total_trades=total_trades,
                           lucro_total=round(lucro_total, 2),
                           perda_total=round(perda_total, 2),
                           roi_diario=roi_diario,
                           datas=datas,
                           rois=rois,
                           ultimos_trades=ultimos_trades)

@app.route('/export/csv')
def export_csv():
    conn = get_db_connection()
    trades = conn.execute('SELECT * FROM trades ORDER BY timestamp DESC').fetchall()
    conn.close()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['symbol', 'tipo', 'preco', 'quantidade', 'lucro', 'timestamp'])
    for t in trades:
        writer.writerow([t['symbol'], t['tipo'], t['preco'], t['quantidade'], t['lucro'], t['timestamp']])
    output.seek(0)
    return send_file(io.BytesIO(output.getvalue().encode()), mimetype='text/csv',
                     as_attachment=True, download_name='trades.csv')

@app.route('/export/pdf')
def export_pdf():
    conn = get_db_connection()
    trades = conn.execute('SELECT * FROM trades ORDER BY timestamp DESC LIMIT 30').fetchall()
    conn.close()
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt="Relatório de Trades - CryptoBot", ln=True, align='C')
    pdf.ln(10)
    for t in trades:
        linha = f"{t['timestamp']} | {t['symbol']} | {t['tipo']} | Preco: {t['preco']} | Qtde: {t['quantidade']} | Lucro: {t['lucro']}"
        pdf.multi_cell(0, 10, linha)
    output = io.BytesIO()
    pdf.output(output)
    output.seek(0)
    return send_file(output, mimetype='application/pdf', as_attachment=True, download_name='relatorio_trades.pdf')

if __name__ == '__main__':
    app.run(debug=True)
