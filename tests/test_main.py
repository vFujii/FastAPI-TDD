from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_product_by_id_success():
    response = client.get("/products/1")
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Arroz 5kg Tipo 1",
        "price": 21.90
    }


def test_get_product_by_id_not_found():
    response = client.get("/products/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Product not found"}
