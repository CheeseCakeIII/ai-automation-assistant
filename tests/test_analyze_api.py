from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_analyze_endpoint_returns_analysis():
    payload = {
        "text": "Requests come via email, manager processes them manually."
    }

    response = client.post("/v1/analyze", json=payload)

    assert response.status_code == 200

    data = response.json()
    assert "analysis" in data

    analysis = data["analysis"]

    # Проверяем ключевые поля
    assert "task_type" in analysis
    assert "automation_potential" in analysis
    assert "summary" in analysis