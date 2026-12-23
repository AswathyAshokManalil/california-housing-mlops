from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


# Test home endpoint
def test_home():
    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "California Housing Prediction API"
    }


# Test health endpoint
def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


# Test valid prediction
def test_prediction():

    payload = {
        "MedInc": 4.5,
        "HouseAge": 25.0,
        "AveRooms": 5.5,
        "AveBedrms": 1.0,
        "Population": 1000.0,
        "AveOccup": 3.0,
        "Latitude": 34.05,
        "Longitude": -118.25
    }

    response = client.post(
        "/predict",
        json=payload
    )

    assert response.status_code == 200

    result = response.json()

    assert "predicted_price_usd" in result

    assert result["predicted_price_usd"] > 0

    assert "model_version" in result


# Test invalid input
def test_invalid_prediction():

    response = client.post(
        "/predict",
        json={"MedInc": 4.5}
    )

    assert response.status_code == 422
