# Quick Note Application

A simple one-page note application built with a Python Flask backend and an SQLite database.

## Features

- Save notes using the `POST /notes` API.
- Retrieve all notes as JSON using the `GET /notes` API.
- Display saved notes on the same page without a page reload.
- Show newest notes first.
- Reject empty notes on the server and in the browser.
- Store notes in SQLite so they remain available after the Flask server restarts.

## Project structure

```text
quick_note_application/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    └── style.css
```

The `notes.db` database file is created automatically when the application starts.

## Requirements

- Python 3.9 or later
- pip

## Setup and run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate it.

   Windows:

   ```bash
   venv\Scripts\activate
   ```

   macOS/Linux:

   ```bash
   source venv/bin/activate
   ```

5. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Start the application:

   ```bash
   python app.py
   ```

7. Open this address in your browser:

   ```text
   http://127.0.0.1:5000
   ```

## API endpoints

### GET /notes

Returns all saved notes as JSON, newest first.

Example response:

```json
[
  {
    "id": 1,
    "text": "My first note",
    "created_at": "2026-12-11T05:30:00+00:00"
  }
]
```

### POST /notes

Saves a note. Send JSON with a `text` property.

Example request body:

```json
{
  "text": "Remember to complete the project"
}
```

A successful request returns HTTP `201 Created`. An empty or whitespace-only note returns HTTP `400 Bad Request` with an error message.

## Database

SQLite creates a `notes` table with these columns:

- `id`: auto-incrementing primary key
- `text`: note content
- `created_at`: UTC date and time when the note was saved

The database is stored in `notes.db` in the project folder. Do not delete this file if you want to keep saved notes.

## Testing checklist

- Save a note and check that it appears immediately.
- Save multiple notes and check that the newest appears first.
- Try to save an empty note; the server should reject it.
- Stop and restart the server; previously saved notes should still appear.
- Open the browser developer tools or use an API client to test `GET /notes` and `POST /notes`.

## Screenshot for submission

Run the app, add one or two sample notes, and take a screenshot of the browser showing the Quick Notes page and saved notes. Save it as `screenshot.png` in the project folder, then include it in your GitHub repository.

## Upload to GitHub

Create a new **public** repository on GitHub. From the project folder, run:

```bash
git init
git add .
git commit -m "Build quick note application"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/quick-note-application.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. Do not upload your virtual environment folder.
