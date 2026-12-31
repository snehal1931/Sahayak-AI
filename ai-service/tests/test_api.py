from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "Running"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_get_all_schemes():
    response = client.get("/schemes/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_existing_scheme():
    response = client.get("/schemes/MAHA001")
    assert response.status_code == 200
    assert response.json()["scheme_id"] == "MAHA001"


def test_get_missing_scheme():
    response = client.get("/schemes/UNKNOWN")
    assert response.status_code == 404


def test_recommend_schemes():
    response = client.post(
        "/schemes/recommend",
        json={
            "beneficiary_categories": [
                "students",
                "persons_with_disabilities"
            ],
            "state": "Maharashtra"
        }
    )

    assert response.status_code == 200

    results = response.json()
    assert len(results) > 0
    assert results[0]["match_score"] == 100.0


def test_eligibility_check():
    response = client.post(
        "/eligibility/check",
        json={
            "scheme_id": "DEMO001",
            "user": {
                "age": 21,
                "income": 180000,
                "state": "Maharashtra"
            }
        }
    )

    assert response.status_code == 200
    assert response.json()["status"] == "potentially_eligible"
