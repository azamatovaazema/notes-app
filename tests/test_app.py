from app import app

def test_health():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"

def test_not_found():
    client = app.test_client()
    resp = client.get("/unknown")
    assert resp.status_code == 404
def test_failure():
    assert False
