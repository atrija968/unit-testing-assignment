import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
import pytest
from app.app import app, store

@pytest.fixture(autouse=True)
def clear_store():
    store.clear()
    yield
    store.clear()

def test_get_items_empty():
    client = app.test_client()
    r = client.get("/api/items")
    assert r.status_code == 200
    assert r.get_json() == []

def test_create_and_get():
    client = app.test_client()
    r = client.post("/api/items", json={"name":"banana"})
    assert r.status_code == 201
    data = r.get_json()
    assert data["id"] == 1 and data["name"] == "banana"

    r2 = client.get("/api/items")
    items = r2.get_json()
    assert len(items) == 1 and items[0]["name"] == "banana"

def test_create_bad_request():
    client = app.test_client()
    r = client.post("/api/items", json={})
    assert r.status_code == 400
