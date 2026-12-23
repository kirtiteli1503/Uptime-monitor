from fastapi.testclient import TestClient

import main

def test_add_list_delete(monkeypatch):
    # fake the website check so the test needs no internet
    monkeypatch.setattr(main, "check", lambda url: {"status": "UP", "response_ms": 10})
    client = TestClient(main.app)

    site = client.post("/sites?url=https://example.com").json()
    assert site["status"] == "UP"
    assert str(site["id"]) in client.get("/sites").json()
    assert client.delete(f"/sites/{site['id']}").status_code == 200

def test_rejects_bad_url():
    client = TestClient(main.app)
    assert client.post("/sites?url=hello").status_code == 400