import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.data.decode() == "Welcome to Flask!"


def test_hello(client):
    response = client.get("/hello/John")
    assert response.status_code == 200
    assert response.data.decode() == "Hello, John!"


def test_add(client):
    response = client.get("/add/10/20")

    assert response.status_code == 200

    data = response.get_json()
    assert data["result"] == 30
