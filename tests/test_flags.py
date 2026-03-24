from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_upsert_and_list() -> None:
    response = client.post(
        "/flags",
        params={"flag_key": "new-dashboard"},
        json={"enabled": True, "rollout_percentage": 50},
    )
    assert response.status_code == 200
    list_response = client.get("/flags")
    assert list_response.status_code == 200
    assert "new-dashboard" in list_response.json()


def test_evaluate_returns_boolean() -> None:
    client.post(
        "/flags",
        params={"flag_key": "search-v2"},
        json={"enabled": True, "rollout_percentage": 30},
    )
    response = client.get("/flags/search-v2/evaluate", params={"user_id": "user-123"})
    assert response.status_code == 200
    assert isinstance(response.json()["enabled"], bool)


def test_missing_flag() -> None:
    response = client.get("/flags/not-exist/evaluate", params={"user_id": "u1"})
    assert response.status_code == 404
