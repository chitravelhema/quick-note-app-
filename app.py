from datetime import datetime, timezone
from pathlib import Path
import sqlite3

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "notes.db"


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_db_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/notes")
def get_notes():
    with get_db_connection() as connection:
        rows = connection.execute(
            "SELECT id, text, created_at FROM notes ORDER BY id DESC"
        ).fetchall()

    return jsonify([
        {
            "id": row["id"],
            "text": row["text"],
            "created_at": row["created_at"]
        }
        for row in rows
    ])


@app.post("/notes")
def create_note():
    data = request.get_json(silent=True) or {}
    note_text = data.get("text", "")

    if not isinstance(note_text, str) or not note_text.strip():
        return jsonify({"error": "Note cannot be empty."}), 400

    cleaned_text = note_text.strip()
    created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")

    with get_db_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO notes (text, created_at) VALUES (?, ?)",
            (cleaned_text, created_at)
        )
        note_id = cursor.lastrowid

    return jsonify({
        "id": note_id,
        "text": cleaned_text,
        "created_at": created_at
    }), 201


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
