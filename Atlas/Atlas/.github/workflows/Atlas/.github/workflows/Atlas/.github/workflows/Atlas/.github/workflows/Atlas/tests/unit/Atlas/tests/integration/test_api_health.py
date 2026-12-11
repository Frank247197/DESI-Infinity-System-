from fastapi.testclient import TestClient
from api_server import app


def test_health_endpoint():
    client = TestClient(app)
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["version"] == "v6.2.0"
