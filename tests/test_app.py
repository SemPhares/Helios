from pathlib import Path

import pytest

import sys


PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app import app


@pytest.fixture
def client():
    app.config.update({
        "TESTING": True
    })
    with app.test_client() as client:
        yield client


def test_landing_page(client):
    response = client.get("/")
    assert response.status_code == 200
    page = response.get_data(as_text=True)
    assert "Helios éclaire vos temps de Parole" in page
