import pytest
from notes_db import NoteDatabase

# Do not change this file. These tests check your notes_db.py.
# Run them with:  pytest -v

@pytest.fixture
def db():
    # ":memory:" makes a temporary database that disappears after each test.
    database = NoteDatabase(":memory:")
    yield database
    database.close()

def test_new_database_is_empty(db):
    assert db.get_all_notes() == []

def test_add_note_returns_the_new_id(db):
    assert db.add_note("Shopping", "Buy bread") == 1
    assert db.add_note("Study", "Read chapter 2") == 2

def test_get_note_returns_the_saved_note(db):
    note_id = db.add_note("Shopping", "Buy bread")
    assert db.get_note(note_id) == {"id": note_id, "title": "Shopping", "content": "Buy bread"}

def test_get_note_that_does_not_exist_returns_none(db):
    assert db.get_note(999) is None

def test_get_all_notes_returns_every_note_in_order(db):
    db.add_note("First", "one")
    db.add_note("Second", "two")
    notes = db.get_all_notes()
    assert len(notes) == 2
    assert notes[0]["title"] == "First"
    assert notes[1]["title"] == "Second"

def test_update_note_changes_title_and_content(db):
    note_id = db.add_note("Old title", "Old content")
    assert db.update_note(note_id, "New title", "New content") is True
    assert db.get_note(note_id) == {"id": note_id, "title": "New title", "content": "New content"}

def test_update_note_that_does_not_exist_returns_false(db):
    assert db.update_note(999, "Title", "Content") is False

def test_delete_note_removes_it(db):
    note_id = db.add_note("Temp", "Delete me")
    assert db.delete_note(note_id) is True
    assert db.get_note(note_id) is None
    assert db.get_all_notes() == []

def test_delete_note_that_does_not_exist_returns_false(db):
    assert db.delete_note(999) is False

def test_add_note_with_empty_title_is_rejected(db):
    with pytest.raises(ValueError):
        db.add_note("   ", "Some content")
    assert db.get_all_notes() == []

def test_update_note_with_empty_title_is_rejected(db):
    note_id = db.add_note("Title", "Content")
    with pytest.raises(ValueError):
        db.update_note(note_id, "", "Content")
    assert db.get_note(note_id)["title"] == "Title"

def test_special_characters_are_saved_safely(db):
    tricky = "Robert'); DROP TABLE notes;--"
    note_id = db.add_note(tricky, "It's a \"test\"")
    assert db.get_note(note_id)["title"] == tricky
    assert len(db.get_all_notes()) == 1

def test_notes_stay_saved_in_a_file(tmp_path):
    filename = str(tmp_path / "test_notes.db")
    first = NoteDatabase(filename)
    first.add_note("Kept", "Still here")
    first.close()
    second = NoteDatabase(filename)
    assert len(second.get_all_notes()) == 1
    assert second.get_all_notes()[0]["title"] == "Kept"
    second.close()