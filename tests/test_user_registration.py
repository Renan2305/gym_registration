from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_user_registration_success():
    response = client.post(
        "/user-registration",
        json={
            "name": "Test joao",
            "email": "joaotest@example.com",
            "address": "123 Test St",
            "post_code": "12345",
            "city": "Testville",
            "date_birth": "2000-01-01",
            "password": "secjosourepass123"
        }
    )
    print(response.json())  # line to see the error
    assert response.status_code == 200
    data = response.json()
    assert "Message" in data
    assert "Test joao" in data ["Message"]