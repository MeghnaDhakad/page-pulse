from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_happy_path():
    # Tests a valid, working URL
    response = client.get("/api/audit?url=https://example.com")
    assert response.status_code == 200
    data = response.json()
    assert "status_code" in data
    assert data["h1_count"] >= 1

def test_failure_invalid_domain():
    # Tests a URL that does not exist
    response = client.get("/api/audit?url=https://this-domain-does-not-exist-12345.com")
    assert response.status_code == 400
    assert "Invalid URL" in response.json()["detail"]

def test_failure_non_html_content():
    # Tests a URL that returns JSON instead of HTML
    response = client.get("/api/audit?url=https://jsonplaceholder.typicode.com/todos/1")
    assert response.status_code == 400
    assert "HTML" in response.json()["detail"]