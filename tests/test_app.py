from app import add, app


def test_home():
    client = app.test_client()
    resp = client.get("/")
    assert resp.status_code == 200
    assert "Hello" in resp.get_json()["message"]


def test_health():
    resp = app.test_client().get("/health")
    assert resp.get_json() == {"status": "ok"}


def test_add():
    assert add(2, 3) == 5
