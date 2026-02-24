from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_event():
    response = client.post("/events", json={
        "event_id": "e1",
        "type": "test_type",
        "payload": {"key": "value"}
    })
    assert response.status_code == 200
    data = response.json()
    assert data["event_id"] == "e1"
    assert data["type"] == "test_type"
    assert data["payload"] == {"key": "value"}
    assert data["status"] in ["created", "duplicate"]

    response = client.post("/events", json={
        "event_id": "e1",
        "type": "test_type",
        "payload": {"key": "value"}
    })
    assert response.status_code == 200
    data = response.json()
    assert data["event_id"] == "e1"
    assert data["type"] == "test_type"
    assert data["payload"] == {"key": "value"}
    assert data["status"] == "duplicate"

    response = client.get("/events/e1")
    assert response.status_code == 200
    data = response.json()
    assert data["event_id"] == "e1"
    assert data["type"] == "test_type"
    assert data["payload"] == {"key": "value"}
    assert data["status"] == "ok"

def test_create_event_validation_empty_event_id():
    response = client.post("/events", json={
        "event_id": "",
        "type": "test_type",
        "payload": {"key": "value"},
    })
    assert response.status_code == 422

def test_create_event_validation_type_too_long():
    response = client.post("/events", json={
        "event_id": "e-valid",
        "type": "x" * 65,  # лимит 64, значит это невалидно
        "payload": {"key": "value"},
    })
    assert response.status_code == 422

def test_create_event_validation_payload_must_be_object():
    response = client.post("/events", json={
        "event_id": "e2",
        "type": "test_type",
        "payload": ["not", "an", "object"],  # ожидается dict/object
    })
    assert response.status_code == 422
