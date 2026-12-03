from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import patch

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "Online"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


@patch("app.main.analyze_error")
def test_analyze_pipeline(mock_analyze):
    mock_analyze.return_value = "Missing requests package. Install it using pip."

    response = client.post(
        "/analyze",
        json={
            "project_name": "E-Commerce Website",
            "status": "Failed",
            "error_log": "ModuleNotFoundError: No module named 'requests'"
        }
    )

    assert response.status_code == 200
    assert response.json()["project"] == "E-Commerce Website"
    assert response.json()["status"] == "Analysis completed"
    assert "Missing requests package" in response.json()["ai_analysis"]
    mock_analyze.assert_called_once()
