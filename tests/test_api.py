from fastapi.testclient import TestClient

from backend.main import app

api = TestClient(app)


def test_list_clients_includes_anna():
    response = api.get("/clients")
    assert response.status_code == 200
    names = [c["name"] for c in response.json()]
    assert "Anna Virtanen" in names


def test_anna_holdings():
    response = api.get("/clients/Anna Virtanen/holdings")
    assert response.status_code == 200
    holdings = {h["ticker"]: h["net_quantity"] for h in response.json()}
    assert holdings == {"NDA-FI": 50, "NOKIA": 60, "SAMPO": 25}


def test_unknown_client_returns_404():
    response = api.get("/clients/Nobody/holdings")
    assert response.status_code == 404