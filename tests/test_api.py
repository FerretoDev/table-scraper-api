from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to the Web Scraping API with FastAPI!"
    }


def test_scrape_endpoint_returns_key_value_rows():
    fake_rows = [["Marca", "Tesla"], ["Modelo", "Model 3"], ["fila", "con", "3 celdas"]]
    with patch("app.routes.scrape_data", return_value=fake_rows) as mock_scrape:
        response = client.get("/scrape", params={"url": "https://example.com/tabla"})

    mock_scrape.assert_called_once_with("https://example.com/tabla")
    assert response.status_code == 200
    assert response.json() == {
        "data": [
            {"key": "Marca", "value": "Tesla"},
            {"key": "Modelo", "value": "Model 3"},
        ]
    }


def test_scrape_endpoint_requires_url():
    response = client.get("/scrape")
    assert response.status_code == 422


def test_scrape_endpoint_reports_scraper_errors():
    with patch("app.routes.scrape_data", side_effect=RuntimeError("timeout")):
        response = client.get("/scrape", params={"url": "https://example.com"})
    assert response.status_code == 500
    assert response.json()["detail"] == "timeout"
