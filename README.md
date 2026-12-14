QUICK NOTE APPLICATION

PROJECT_NAME = "Quick Note Application"
LANGUAGE = "Python"
FRAMEWORK = "Flask"
DATABASE = "SQLite"
FRONTEND = ["HTML", "CSS", "JavaScript"]

1. PROJECT DESCRIPTION

A simple web-based application used to create, save, and view notes using Python Flask and SQLite.

2. FEATURES

1. Create Notes
2. Save Notes
3. View Saved Notes
4. SQLite Database Storage
5. Newest Notes First
6. Empty Note Validation
7. No Page Reload

3. PROJECT STRUCTURE

quick-note-app/
│
├── app.py
├── notes.db
├── requirements.txt
├── README.md
│
└── templates/
    └── index.html

4. INSTALLATION

pip install flask

5. RUN APPLICATION

python app.py

6. OPEN APPLICATION

http://127.0.0.1:5000

7. API ROUTES

GET  /notes
POST /notes

8. DATABASE TABLE

CREATE TABLE notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT NOT NULL,
    created_at TEXT NOT NULL
);

9. VALIDATION

if not text:
    return {"error": "Note cannot be empty"}, 400

10. TESTING

✓ Save a new note
✓ Display all saved notes
✓ Reject empty notes
✓ Display newest notes first
✓ Preserve notes after server restart
