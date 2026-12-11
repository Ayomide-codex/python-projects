import pytest
from app import create_app

# Do not change this file. These tests check your app.py.
# Run them with:  pytest -v

@pytest.fixture
def client(tmp_path):
    app = create_app(str(tmp_path / "test_notes.db"))
    app.config["TESTING"] = True
    return app.test_client()

def make_note(client, title="Shopping", content="Buy bread"):
    return client.post("/notes", json={"title": title, "content": content})

def test_list_is_empty_at_the_start(client):
    response = client.get("/notes")
    assert response.status_code == 200
    assert response.get_json() == []

def test_create_note_returns_201_and_the_note(client):
    response = make_note(client)
    assert response.status_code == 201
    assert response.get_json() == {"id": 1, "title": "Shopping", "content": "Buy bread"}

def test_create_without_json_returns_400(client):
    response = client.post("/notes")
    assert response.status_code == 400
    assert "error" in response.get_json()

def test_create_with_empty_title_returns_400(client):
    response = make_note(client, title="   ")
    assert response.status_code == 400
    assert client.get("/notes").get_json() == []

def test_create_with_missing_content_returns_400(client):
    response = client.post("/notes", json={"title": "Only a title"})
    assert response.status_code == 400

def test_create_with_wrong_types_returns_400(client):
    response = client.post("/notes", json={"title": 5, "content": "text"})
    assert response.status_code == 400

def test_list_returns_every_note(client):
    make_note(client, "First", "one")
    make_note(client, "Second", "two")
    notes = client.get("/notes").get_json()
    assert len(notes) == 2
    assert notes[0]["title"] == "First"
    assert notes[1]["title"] == "Second"

def test_get_one_note(client):
    make_note(client)
    response = client.get("/notes/1")
    assert response.status_code == 200
    assert response.get_json()["title"] == "Shopping"

def test_get_missing_note_returns_404_with_an_error(client):
    response = client.get("/notes/999")
    assert response.status_code == 404
    assert response.get_json() == {"error": "Note not found."}

def test_update_note(client):
    make_note(client)
    response = client.put("/notes/1", json={"title": "Updated", "content": "New text"})
    assert response.status_code == 200
    assert response.get_json() == {"id": 1, "title": "Updated", "content": "New text"}
    assert client.get("/notes/1").get_json()["title"] == "Updated"

def test_update_missing_note_returns_404(client):
    response = client.put("/notes/999", json={"title": "Title", "content": "Content"})
    assert response.status_code == 404
    assert response.get_json() == {"error": "Note not found."}

def test_update_with_bad_data_returns_400(client):
    make_note(client)
    response = client.put("/notes/1", json={"title": "", "content": "Content"})
    assert response.status_code == 400
    assert client.get("/notes/1").get_json()["title"] == "Shopping"

def test_delete_note(client):
    make_note(client)
    response = client.delete("/notes/1")
    assert response.status_code == 200
    assert response.get_json() == {"message": "Note deleted."}
    assert client.get("/notes/1").status_code == 404

def test_delete_missing_note_returns_404(client):
    response = client.delete("/notes/999")
    assert response.status_code == 404
    assert response.get_json() == {"error": "Note not found."}