import sqlite3
from flask import Flask, request, jsonify, send_file

app = Flask(__name__)
BANCO = "sensores.db"


def conectar():
    con = sqlite3.connect(BANCO)
    con.row_factory = sqlite3.Row
    return con


# Criação da tabela:
with conectar() as con:
    con.execute("""
        CREATE TABLE IF NOT EXISTS leituras (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            sensorId  TEXT NOT NULL,
            value     REAL NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)


# Recebe uma leitura do simulador e grava no banco
@app.post("/api/sensor/data")
def receber():
    dados = request.get_json(silent=True)
    if not dados or not all(campo in dados for campo in ("sensorId", "value", "timestamp")):
        return jsonify({"erro": "JSON inválido ou campos faltando"}), 400

    with conectar() as con:
        con.execute(
            "INSERT INTO leituras (sensorId, value, timestamp) VALUES (?, ?, ?)",
            (dados["sensorId"], dados["value"], dados["timestamp"]),
        )
    return jsonify({"status": "ok"}), 201


# Devolve as leituras mais recentes para o dashboard
@app.get("/api/sensor/data")
def listar():
    limite = request.args.get("limit", 200, type=int)
    with conectar() as con:
        linhas = con.execute(
            "SELECT * FROM leituras ORDER BY id DESC LIMIT ?", (limite,)
        ).fetchall()
    return jsonify([dict(linha) for linha in linhas])


# Página do dashboard
@app.get("/")
def dashboard():
    return send_file("dashboard.html")


if __name__ == "__main__":
    app.run(port=8080)
