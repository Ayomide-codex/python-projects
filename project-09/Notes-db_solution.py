import sqlite3

class NoteDatabase:
    def __init__(self, filename="notes.db"):
        self.connection = sqlite3.connect(filename)
        self.connection.row_factory = sqlite3.Row
        self.create_table()

    def create_table(self):
        self.connection.execute(
            "CREATE TABLE IF NOT EXISTS notes ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "title TEXT NOT NULL, "
            "content TEXT NOT NULL)"
        )
        self.connection.commit()

    def add_note(self, title, content):
        if title.strip() == "":
            raise ValueError("Title cannot be empty.")
        cursor = self.connection.execute(
            "INSERT INTO notes (title, content) VALUES (?, ?)",
            (title, content),
        )
        self.connection.commit()
        return cursor.lastrowid

    def get_note(self, note_id):
        row = self.connection.execute(
            "SELECT id, title, content FROM notes WHERE id = ?",
            (note_id,),
        ).fetchone()
        if row is None:
            return None
        return dict(row)

    def get_all_notes(self):
        rows = self.connection.execute(
            "SELECT id, title, content FROM notes ORDER BY id"
        ).fetchall()
        return [dict(row) for row in rows]

    def update_note(self, note_id, title, content):
        if title.strip() == "":
            raise ValueError("Title cannot be empty.")
        cursor = self.connection.execute(
            "UPDATE notes SET title = ?, content = ? WHERE id = ?",
            (title, content, note_id),
        )
        self.connection.commit()
        return cursor.rowcount == 1

    def delete_note(self, note_id):
        cursor = self.connection.execute(
            "DELETE FROM notes WHERE id = ?",
            (note_id,),
        )
        self.connection.commit()
        return cursor.rowcount == 1

    def close(self):
        self.connection.close()