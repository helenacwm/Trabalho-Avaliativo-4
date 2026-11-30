import random
import time
from datetime import datetime, timezone

import requests

URL = "http://localhost:8080/api/sensor/data"
INTERVALO = 5  # intervalo em segundos entre cada rodada de leitura

# Cada sensor possui um identificador fixo, tipo e uma função que gera o valor
SENSORES = [
    ("T010", "temperature", lambda: round(random.uniform(18, 30), 1)),   # °C
    ("U020", "humidity",    lambda: round(random.uniform(40, 80), 1)),   # %
    ("L030", "luminosity",  lambda: round(random.uniform(0, 1000))),     # lux
    ("M040", "motion",      lambda: random.choice([0, 1])),              # 1 = movimento
]

print(f"Simulador iniciado. Enviando para {URL} a cada {INTERVALO}s. Ctrl+C para parar.")

try:
    while True:
        for sensor_id, tipo, gerar_valor in SENSORES:
            leitura = {
                "sensorId": sensor_id,
                "type": tipo,
                "value": gerar_valor(),
                "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            }
            try:
                resposta = requests.post(URL, json=leitura, timeout=5)
                print(f"[ENVIADO] {leitura} -> HTTP {resposta.status_code}")
            except requests.RequestException:
                print(f"[FALHA]   {sensor_id}: não foi possível conectar à API")
        time.sleep(INTERVALO)
except KeyboardInterrupt:
    print("\nSimulador encerrado.")
