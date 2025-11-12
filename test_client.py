import requests, json, random

BASE = "http://127.0.0.1:8000"

def teste_ok():
    payload = {"pressao": 2.1, "temperatura": 68.0, "vazao": 15.5, "nivel": 0.48}
    r = requests.post(f"{BASE}/telemetria", json=payload, timeout=5)
    print("Normal:", r.status_code, r.json())

def teste_anomalia():
    payload = {"pressao": 3.3, "temperatura": 86.2, "vazao": 22.5, "nivel": 0.18}
    r = requests.post(f"{BASE}/telemetria", json=payload, timeout=5)
    print("Anomalia:", r.status_code, r.json())

def teste_aleatorio(n=5):
    for _ in range(n):
        payload = {
            "pressao": random.uniform(1.6, 3.4),
            "temperatura": random.uniform(60.0, 90.0),
            "vazao": random.uniform(12.0, 24.0),
            "nivel": random.uniform(0.1, 0.8)
        }
        r = requests.post(f"{BASE}/telemetria", json=payload, timeout=5)
        print("Aleatorio:", r.status_code, r.json())

if __name__ == "__main__":
    print(requests.get(f"{BASE}/saude").json())
    teste_ok()
    teste_anomalia()
    teste_aleatorio(3)
    print(requests.get(f"{BASE}/metricas").json())
