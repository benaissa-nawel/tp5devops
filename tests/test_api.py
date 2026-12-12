from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["application"] == "SecureIDS"

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["model_loaded"] is True

def test_predict_benign_like_flow():
    response = client.post("/predict", json={
        "duration": 2.1, "src_bytes": 1200, "dst_bytes": 900,
        "count": 7, "srv_count": 5, "failed_logins": 0
    })
    assert response.status_code == 200
    assert response.json()["prediction"] in ["BENIGN", "INTRUSION"]
    assert 0 <= response.json()["confidence"] <= 1

def test_predict_rejects_negative_values():
    response = client.post("/predict", json={
        "duration": -1, "src_bytes": 1200, "dst_bytes": 900,
        "count": 7, "srv_count": 5, "failed_logins": 0
    })
    assert response.status_code == 422

def test_metrics():
    response = client.get("/metrics")
    assert response.status_code == 200
    assert "ids_requests_total" in response.text
