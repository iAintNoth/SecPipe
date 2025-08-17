import requests

BASE_URL = "http://localhost:5000"

def test_home_e2e():
    response = requests.get(f"{BASE_URL}/")
    assert response.status_code == 200
    assert "Hello, DevSecOps World!" in response.json()["message"]

def test_health_e2e():
    response = requests.get(f"{BASE_URL}/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
