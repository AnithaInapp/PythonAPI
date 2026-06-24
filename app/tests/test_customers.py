from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200


def test_create_customer():
    response = client.post(
        "/customers/",
        json={
            "name": "John",
            "email": "john@test.com",
            "phone": "9999999999"
        }
    )

    assert response.status_code == 200