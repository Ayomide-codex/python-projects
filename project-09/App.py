from flask import Flask, g, jsonify, request
from notes_db import NoteDatabase

# A REST API lets other programs (a website, a phone app, Postman) use your notes
# by sending HTTP requests and getting JSON back.
#
#   Method   URL           What it does              Success code
#   GET      /notes        list all notes            200
#   POST     /notes        create a note             201
#   GET      /notes/<id>   get one note              200
#   PUT      /notes/<id>   change a note             200
#   DELETE   /notes/<id>   delete a note             200
#
# Error codes: 400 = the request was bad (wrong or missing data),
#              404 = that note does not exist.
#
# jsonify(something) turns a dictionary or list into a JSON response.
# Return it with a status code:  return jsonify(note), 200

def create_app(db_filename="notes.db"):
    app = Flask(__name__)

    # --- Given: opens one database connection per request, closes it afterwards ---
    def get_db():
        if "db" not in g:
            g.db = NoteDatabase(db_filename)
        return g.db

    @app.teardown_appcontext
    def close_db(error):
        db = g.pop("db", None)
        if db is not None:
            db.close()
    # --- End of the given part ---

    def get_note_fields():
        # TODO 1: read the JSON the client sent: data = request.get_json(silent=True)
        # Return (None, None) if:
        #   - data is not a dictionary (use isinstance(data, dict)),
        #   - data.get("title") or data.get("content") is not text (isinstance(..., str)),
        #   - the title is empty or only spaces (title.strip() == "").
        # Otherwise return (title, content).
        pass

    @app.route("/notes", methods=["GET"])
    def list_notes():
        # TODO 2: return all notes with status 200.
        # Use get_db().get_all_notes() and jsonify.
        pass

    @app.route("/notes", methods=["POST"])
    def create_note():
        # TODO 3: title, content = get_note_fields()
        # If title is None, return jsonify({"error": "..."}) with status 400.
        # Otherwise add the note (db = get_db(), db.add_note(...)),
        # then return the saved note (db.get_note(new_id)) with status 201.
        pass

    @app.route("/notes/<int:note_id>", methods=["GET"])
    def get_one_note(note_id):
        # TODO 4: get the note. If it is None return
        # jsonify({"error": "Note not found."}) with status 404.
        # Otherwise return the note with status 200.
        pass

    @app.route("/notes/<int:note_id>", methods=["PUT"])
    def update_note(note_id):
        # TODO 5: read the fields like in create_note (400 if bad).
        # Call db.update_note(note_id, title, content).
        # If it returns False, return the 404 error (note not found).
        # Otherwise return the updated note (db.get_note(note_id)) with status 200.
        pass

    @app.route("/notes/<int:note_id>", methods=["DELETE"])
    def delete_note(note_id):
        # TODO 6: call db.delete_note(note_id).
        # If it returns False, return the 404 error.
        # Otherwise return jsonify({"message": "Note deleted."}) with status 200.
        pass

    return app

if __name__ == "__main__":
    # TODO 7: create the app with create_app() and start it with app.run(debug=True).
    # (debug=True is only for learning on your own PC, never for a live website.)
    pass