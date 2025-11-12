# Treino de modelo de detecção de anomalias para sensores industriais
from sklearn.ensemble import IsolationForest
import numpy as np
import joblib
import json

rng = np.random.default_rng(42)
n_norm = 1000
pressao = rng.normal(2.0, 0.25, n_norm)
temperatura = rng.normal(70.0, 3.5, n_norm)
vazao = rng.normal(15.0, 1.8, n_norm)
nivel = rng.normal(0.5, 0.08, n_norm)
X_norm = np.column_stack([pressao, temperatura, vazao, nivel])

n_out = 40
pressao_o = rng.normal(3.2, 0.3, n_out)
temperatura_o = rng.normal(85.0, 4.0, n_out)
vazao_o = rng.normal(22.0, 2.0, n_out)
nivel_o = rng.normal(0.15, 0.05, n_out)
X_out = np.column_stack([pressao_o, temperatura_o, vazao_o, nivel_o])

X = np.vstack([X_norm, X_out])

clf = IsolationForest(n_estimators=200, contamination=float(n_out)/X.shape[0], random_state=42)
clf.fit(X)

joblib.dump(clf, "modelo_isoforest.pkl")
meta = {
    "versao_modelo": "1.0.0",
    "algoritmo": "IsolationForest",
    "features": ["pressao", "temperatura", "vazao", "nivel"],
    "contamination": float(n_out)/X.shape[0],
    "n_estimators": 200,
    "random_state": 42
}
open("modelo_meta.json", "w").write(json.dumps(meta, indent=2))

print("Modelo treinado e salvo como modelo_isoforest.pkl")
