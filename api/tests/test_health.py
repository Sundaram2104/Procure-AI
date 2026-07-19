"""
Milestone 0's only test: confirm the FastAPI app boots and the /health
endpoint responds. Every future milestone adds its own test_*.py file here
following the same pattern (import app, use TestClient, assert on responses).
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert "environment" in body
