from app import create_app

client = create_app().test_client()

def test_health():
    assert client.get("/health").status_code == 200

def test_chat():
    r = client.post("/api/chat", json={"message": "Budget"})
    assert r.status_code == 200
    assert "response" in r.json

def test_empty():
    assert client.post("/api/chat", json={"message": ""}).status_code == 400

def test_missing():
    assert client.post("/api/chat", json={}).status_code == 400

def test_invalid_json():
    assert client.post("/api/chat", data="{", content_type="application/json").status_code == 400

def test_long():
    assert client.post("/api/chat", json={"message": "a" * 1001}).status_code == 400

def test_type():
    assert client.post("/api/chat", json={"message": 123}).status_code == 400