# Contact Book — Flask + SQLite

A simple web app to store and search contacts (name + address) using Flask and SQLite.

---

## Project Structure

```
web_app/
├── app.py              # Flask application
├── contacts.db         # SQLite database (auto-created on first run)
├── templates/
│   └── index.html      # Frontend UI
└── README.md
```

---

## Requirements

- Python 3.8+
- Flask

---

## Setup & Installation

### 1. Clone or navigate to the project directory

```bash
cd web_app
```

### 2. Create and activate a virtual environment (recommended)

```bash
python3 -m venv .venv
source .venv/bin/activate      # Linux / macOS
.venv\Scripts\activate         # Windows
```

### 3. Install Flask

```bash
pip install flask
```

---

## Running the Server

```bash
python app.py
```

You should see output like:

```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

Open your browser and go to:

```
http://127.0.0.1:5000
```

---

## Using the App

### Add a Contact

1. Fill in the **Name** field (e.g. `John Doe`).
2. Fill in the **Address** field (e.g. `123 Main St, New York`).
3. Click **Add Contact** or press `Enter`.
4. A green confirmation message will appear on success.

### Search for a Contact

1. Type a name (or partial name) in the **Search by Name** field.
2. Click **Search** or press `Enter`.
3. All matching contacts and their addresses will be displayed below.

---

## API Endpoints

| Method | Endpoint  | Description              |
|--------|-----------|--------------------------|
| GET    | `/`       | Serves the web UI        |
| POST   | `/add`    | Add a new contact        |
| GET    | `/search` | Search contacts by name  |

### POST `/add`

**Request body (JSON):**
```json
{
  "name": "John Doe",
  "address": "123 Main St, New York"
}
```

**Response:**
```json
{
  "message": "Contact 'John Doe' added successfully."
}
```

### GET `/search?name=John`

**Response:**
```json
{
  "results": [
    { "name": "John Doe", "address": "123 Main St, New York" }
  ]
}
```

---

## Notes

- The SQLite database file `contacts.db` is created automatically in the project directory on first run.
- Search is **case-insensitive partial match** — searching `jo` will match `John`, `Joe`, etc.
- Running with `debug=True` is suitable for development only. For production, use a WSGI server like **Gunicorn**.
