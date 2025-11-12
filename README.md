# Live Session 2 — Caso Inteligência Embutida Hands‑On
**Tema:** Indústria 4.0 — Microserviço de Telemetria com **Inteligência Embutida** (detecção de anomalias para ação automática em válvulas/bombas)

Este pacote implementa **um caso completo** contemplando: modelagem arquitetural, código, API real com FastAPI, modelo de IA embutido, observabilidade básica e artefatos de teste.

## Arquitetura (Resumo)
- **Ingestão**: endpoint `/telemetria` recebe leituras de sensores (`pressao`, `temperatura`, `vazao`, `nivel`).
- **IA embutida**: o serviço executa um modelo de detecção de anomalias (IsolationForest) **dentro da API** para classificar leitura como normal/anômala.
- **Ação automática**: com base no resultado, o serviço sugere **ação de controle** (ex.: "reduzir vazão", "abrir válvula de alívio") e grava log.
- **Observabilidade**: métricas simples (contagem de anomalias, média móvel) e log estruturado.
- **Governança**: versionamento do modelo, rastreio de features e parâmetros no retorno.

## Passo a passo rápido
1. Crie e ative um ambiente Python 3.10+
2. Instale dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Treine e salve o modelo:
   ```bash
   python model_train.py
   ```
4. Rode o serviço:
   ```bash
   uvicorn fastapi_app:app --reload --port 8000
   ```
5. Teste:
   ```bash
   python test_client.py
   # ou via curl:
   curl -X POST http://127.0.0.1:8000/telemetria -H "Content-Type: application/json" -d '{"pressao": 2.1, "temperatura": 68.0, "vazao": 15.5, "nivel": 0.4}'
   ```

## Endpoints
- `POST /telemetria` — envia uma leitura de sensores e recebe JSON com decisão e ação sugerida.
- `GET /saude` — healthcheck
- `GET /metricas` — métricas simples da sessão

## Notebook
Abra o `02_Notebook_CasoUnico.ipynb` para executar o treino do modelo e simular previsões locais.
