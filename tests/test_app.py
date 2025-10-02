from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app import create_app


@pytest.fixture()
def app():
    app = create_app()
    app.config.update({
        "TESTING": True,
    })
    yield app


@pytest.fixture()
def client(app):
    return app.test_client()


def test_index_route_renders(client):
    response = client.get("/")
    assert response.status_code == 200
    body = response.get_data(as_text=True)
    assert "Helios" in body
    assert "Lancer la méditation" in body


def test_meditation_route_renders(client):
    response = client.get("/meditation")
    assert response.status_code == 200
    assert "Nouvelle inspiration" in response.get_data(as_text=True)
