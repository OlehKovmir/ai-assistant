from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_chat_jira():
    response = client.post("/chat", json={"message": "jira zadania"})
    assert response.status_code == 200
    data = response.json()

    assert "Sprawdziłam" in data["response"]
    assert "Jira" in data["sources"]