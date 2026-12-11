from flask import Flask, g, jsonify, request
from notes_db import NoteDatabase

def create_app(db_filename="notes.db"):
    app = Flask(__name__)

    def get_db():
        if "db" not in g:
            g.db = NoteDatabase(db_filename)
        return g.db

    @app.teardown_appcontext
    def close_db(error):
        db = g.pop("db", None)
        if db is not None:
            db.close()

    def get_note_fields():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return None, None
        title = data.get("title")
        content = data.get("content")
        if not isinstance(title, str) or not isinstance(content, str):
            return None, None
        if title.strip() == "":
            return None, None
        return title, content

    @app.route("/notes", methods=["GET"])
    def list_notes():
        return jsonify(get_db().get_all_notes()), 200

    @app.route("/notes", methods=["POST"])
    def create_note():
        title, content = get_note_fields()
        if title is None:
            return jsonify({"error": "Send JSON with a non-empty 'title' and a 'content' text."}), 400
        db = get_db()
        note_id = db.add_note(title, content)
        return jsonify(db.get_note(note_id)), 201

    @app.route("/notes/<int:note_id>", methods=["GET"])
    def get_one_note(note_id):
        note = get_db().get_note(note_id)
        if note is None:
            return jsonify({"error": "Note not found."}), 404
        return jsonify(note), 200

    @app.route("/notes/<int:note_id>", methods=["PUT"])
    def update_note(note_id):
        title, content = get_note_fields()
        if title is None:
            return jsonify({"error": "Send JSON with a non-empty 'title' and a 'content' text."}), 400
        db = get_db()
        if not db.update_note(note_id, title, content):
            return jsonify({"error": "Note not found."}), 404
        return jsonify(db.get_note(note_id)), 200

    @app.route("/notes/<int:note_id>", methods=["DELETE"])
    def delete_note(note_id):
        if not get_db().delete_note(note_id):
            return jsonify({"error": "Note not found."}), 404
        return jsonify({"message": "Note deleted."}), 200

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)