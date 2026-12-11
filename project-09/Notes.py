import sqlite3

# A class is a blueprint. NoteDatabase bundles the database connection
# and every action on notes in one place.
# "self" means "this object": self.connection is the connection this object keeps.
#
# A note is a dictionary: {"id": 1, "title": "Shopping", "content": "Buy bread"}
#
# SQL tips:
# - Always put values in with ? placeholders and a tuple, never by joining strings.
#   Joining strings lets attackers inject SQL ("SQL injection"). Placeholders are safe.
# - After INSERT, UPDATE or DELETE call self.connection.commit() to save the change.

class NoteDatabase:
    def __init__(self, filename="notes.db"):
        # TODO 1: connect to the database file:
        #   self.connection = sqlite3.connect(filename)
        # Then set self.connection.row_factory = sqlite3.Row
        # (this lets you turn a row into a dictionary with dict(row)).
        # Then call self.create_table().
        pass

    def create_table(self):
        # TODO 2: run this SQL with self.connection.execute(...), then commit:
        #   CREATE TABLE IF NOT EXISTS notes (
        #       id INTEGER PRIMARY KEY AUTOINCREMENT,
        #       title TEXT NOT NULL,
        #       content TEXT NOT NULL)
        pass

    def add_note(self, title, content):
        # TODO 3: if the title is empty or only spaces (title.strip() == ""),
        # raise ValueError("Title cannot be empty.")
        # Otherwise run:
        #   INSERT INTO notes (title, content) VALUES (?, ?)    with the tuple (title, content)
        # Commit, then return the id of the new note: cursor.lastrowid
        # (cursor is what execute() returns).
        pass

    def get_note(self, note_id):
        # TODO 4: run:
        #   SELECT id, title, content FROM notes WHERE id = ?    with (note_id,)
        # and call .fetchone() on the result.
        # If it is None, return None. Otherwise return dict(row).
        pass

    def get_all_notes(self):
        # TODO 5: run:
        #   SELECT id, title, content FROM notes ORDER BY id
        # call .fetchall(), and return a list of dictionaries: [dict(row) for row in rows]
        pass

    def update_note(self, note_id, title, content):
        # TODO 6: reject an empty title with ValueError, like add_note.
        # Run:
        #   UPDATE notes SET title = ?, content = ? WHERE id = ?   with (title, content, note_id)
        # Commit. Return True if cursor.rowcount == 1, otherwise False
        # (rowcount is how many rows the command changed).
        pass

    def delete_note(self, note_id):
        # TODO 7: run:
        #   DELETE FROM notes WHERE id = ?    with (note_id,)
        # Commit. Return True if cursor.rowcount == 1, otherwise False.
        pass

    def close(self):
        # TODO 8: close the connection (self.connection.close()).
        pass