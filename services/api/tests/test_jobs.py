from fastapi.testclient import TestClient
from taskhub_api.main import app

client = TestClient(app)

def test_create_and_get_job():
    r = client.post("/jobs", json={"payload": {"x": 1}})
    assert r.status_code == 200
    job_id = r.json()["id"]

    r2 = client.get(f"/jobs/{job_id}")
    assert r2.status_code == 200
    body = r2.json()
    assert body["id"] == job_id
    assert body["payload"]["x"] == 1
