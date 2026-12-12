import os
from pathlib import Path
import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from prometheus_client import Counter, Histogram, generate_latest
from fastapi.responses import Response

APP_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = Path(os.getenv("MODEL_PATH", APP_DIR / "model" / "ids_model.joblib"))

app = FastAPI(
    title="SecureIDS - Intrusion Detection API",
    description="Détection pédagogique d'activités réseau suspectes à partir de caractéristiques de flux.",
    version="1.0.0"
)

model = None
REQUESTS = Counter("ids_requests_total", "Nombre total de prédictions IDS")
ERRORS = Counter("ids_errors_total", "Nombre total d'erreurs IDS")
LATENCY = Histogram("ids_prediction_seconds", "Durée des prédictions IDS")

class NetworkFlow(BaseModel):
    duration: float = Field(ge=0, description="Durée du flux en secondes")
    src_bytes: float = Field(ge=0, description="Octets envoyés par la source")
    dst_bytes: float = Field(ge=0, description="Octets envoyés vers la destination")
    count: int = Field(ge=0, description="Nombre de connexions récentes depuis la source")
    srv_count: int = Field(ge=0, description="Nombre de connexions récentes vers le service")
    failed_logins: int = Field(ge=0, description="Nombre d'échecs d'authentification observés")

def load_model():
    global model
    if model is None:
        if not MODEL_PATH.exists():
            raise RuntimeError(f"Modèle introuvable : {MODEL_PATH}")
        model = joblib.load(MODEL_PATH)
    return model

@app.get("/")
def home():
    return {
        "application": "SecureIDS",
        "message": "SecureIDS API - Version 2 (Deuxième livraison CD)",
        "model": "RandomForest pré-entraîné (jeu synthétique pédagogique)"
    }

@app.get("/health")
def health():
    try:
        load_model()
        return {"status": "healthy", "model_loaded": True}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=str(exc))

@app.post("/predict")
def predict(flow: NetworkFlow):
    REQUESTS.inc()
    try:
        values = [[flow.duration, flow.src_bytes, flow.dst_bytes,
                   flow.count, flow.srv_count, flow.failed_logins]]
        with LATENCY.time():
            clf = load_model()
            prediction = int(clf.predict(np.asarray(values))[0])
            probabilities = clf.predict_proba(np.asarray(values))[0]
        return {
            "prediction": "INTRUSION" if prediction == 1 else "BENIGN",
            "class_id": prediction,
            "confidence": round(float(max(probabilities)), 4)
        }
    except Exception as exc:
        ERRORS.inc()
        raise HTTPException(status_code=500, detail="Erreur pendant la prédiction.")

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain; version=0.0.4")
