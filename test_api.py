import pytest
import crud

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database import Base
from main import app


client = TestClient(app)


@pytest.fixture(autouse=True)
def setup_database(tmp_path, monkeypatch):
    engine = create_engine(
        f"sqlite:///{tmp_path / 'test.db'}"
    )

    Base.metadata.create_all(bind=engine)

    monkeypatch.setattr(
        crud,
        "SessionLocal",
        sessionmaker(bind=engine)
    )

    yield

    engine.dispose()


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_add_website():
    response = client.post("/websites", json={
        "name": "github",
        "url": "https://github.com"
    })

    assert response.status_code == 201

    website_id = response.json()["id"]

    response = client.get(f"/websites/{website_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "github"


def test_website_not_found():
    response = client.get("/website/99999")
    assert response.status_code == 404


def test_list_website():
    response = client.get("/websites")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
