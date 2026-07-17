from fastapi.testclient import TestClient

from app.main import app


def test_root_endpoint() -> None:
    client = TestClient(app)
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"].startswith("FastAPI")


def test_db_health_endpoint() -> None:
    client = TestClient(app)
    response = client.get("/health/db")
    assert response.status_code in {200, 503}
    assert "status" in response.json()
