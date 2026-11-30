# Sistema IoT: simulador, API REST e dashboard

```
simulador.py  --POST JSON-->  api.py (porta 8080)  -->  sensores.db (SQLite)
                                    |
dashboard.html  <--GET JSON---------+
```

| Arquivo | O que faz |
|---|---|
| `simulador.py` | 4 sensores (T010 temperatura, U020 umidade, L030 luminosidade, M040 movimento). A cada 5 s gera uma leitura de cada um e envia por POST para `http://localhost:8080/api/sensor/data`. Mostra `[ENVIADO]` ou `[FALHA]` no terminal. Ctrl+C encerra. |
| `api.py` | API em Flask. `POST /api/sensor/data` grava a leitura no SQLite (sensorId, value, timestamp). `GET /api/sensor/data?limit=N` devolve as N leituras mais recentes. `GET /` abre o dashboard. |
| `dashboard.html` | Busca as leituras na API a cada 3 s e mostra a última leitura de cada sensor, um gráfico por sensor (Chart.js) e uma tabela com as 20 leituras mais recentes. |

## Como executar

Na pasta do projeto:

```bash
pip install -r requirements.txt   # instala Flask e requests (só na primeira vez)
python api.py                     # terminal 1: API na porta 8080
python simulador.py               # terminal 2: simulador
```

Depois, abra **http://localhost:8080** no navegador. Os gráficos usam o Chart.js carregado da internet.

Para ver o banco: abra `sensores.db` no DB Browser for SQLite ou rode
`sqlite3 sensores.db "SELECT * FROM leituras ORDER BY id DESC LIMIT 10;"`

## Roteiro sugerido para o vídeo

1. **Arquitetura:** mostrar o diagrama acima. São três partes independentes que conversam por HTTP.
2. **Código:**
   - `simulador.py`: a lista `SENSORES`, a montagem do JSON, o `requests.post`, o `try/except` de falha e o Ctrl+C.
   - `api.py`: o `CREATE TABLE`, a rota POST com a checagem dos campos e o `INSERT`, e a rota GET.
   - `dashboard.html`: o `fetch` e as três partes (cartões, gráficos e tabela), atualizadas pelo `setInterval`.
3. **Demonstração:**
   - Subir a API, abrir o dashboard (vazio), iniciar o simulador.
   - Mostrar os `[ENVIADO] ... 201` nos terminais e o dashboard se atualizando.
   - Abrir o `sensores.db` para mostrar os dados gravados.
4. **Extra:**
   - Parar a API: o simulador mostra `[FALHA]`.
   - Subir de novo: os envios voltam, e os dados antigos continuam no banco.
