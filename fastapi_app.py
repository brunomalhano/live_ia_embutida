from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib
import numpy as np
import json
from collections import deque

app = FastAPI(
    title="Telemetria Industrial com Inteligência Embutida",
    version="1.0.0",
    description="Detecção de anomalias e sugestão de ação automática a partir de sensores."
)

MODEL_PATH = "modelo_isoforest.pkl"
META_PATH = "modelo_meta.json"
clf = joblib.load(MODEL_PATH)
META = json.loads(open(META_PATH).read())

buffer_pressao = deque(maxlen=50)
buffer_anomalias = 0
buffer_total = 0

class Leitura(BaseModel):
    pressao: float = Field(..., description="bar")
    temperatura: float = Field(..., description="°C")
    vazao: float = Field(..., description="m3/h")
    nivel: float = Field(..., description="fração 0..1")

def _sugerir_acao(anomalia: bool, leitura: Leitura) -> str:
    if not anomalia:
        return "operacao_normal"
    if leitura.pressao > 2.8 and leitura.nivel < 0.3:
        return "abrir_valvula_alivio"
    if leitura.temperatura > 80.0:
        return "reduzir_vazao"
    return "inspecao_manual"

@app.get("/saude")
def saude():
    return {"status": "ok", "modelo": META.get("versao_modelo", "desconhecida")}

@app.get("/metricas")
def metricas():
    media_movel_pressao = float(np.mean(buffer_pressao)) if len(buffer_pressao) > 0 else None
    return {
        "anomalias_detectadas": int(buffer_anomalias),
        "leituras_total": int(buffer_total),
        "media_movel_pressao": media_movel_pressao
    }

@app.post("/telemetria")
def telemetria(leitura: Leitura):
    global buffer_anomalias, buffer_total
    X = np.array([[leitura.pressao, leitura.temperatura, leitura.vazao, leitura.nivel]])
    score = float(clf.decision_function(X)[0])
    pred = int(clf.predict(X)[0])  # 1 normal, -1 anomalia
    anomalia = (pred == -1)

    buffer_total += 1
    buffer_pressao.append(leitura.pressao)
    if anomalia:
        buffer_anomalias += 1

    acao = _sugerir_acao(anomalia, leitura)

    return {
        "anomalia": anomalia,
        "score": score,
        "acao_sugerida": acao,
        "versao_modelo": META.get("versao_modelo"),
        "features": leitura.dict(),
        "metrica_sessao": {
            "anomalias_detectadas": buffer_anomalias,
            "leituras_total": buffer_total,
            "media_movel_pressao": float(np.mean(buffer_pressao)) if len(buffer_pressao) > 0 else None
        }
    }

@app.post("/detectar")
def detectar(leitura: Leitura):
    """Alias para o endpoint /telemetria - detecta anomalias nos dados dos sensores"""
    return telemetria(leitura)
