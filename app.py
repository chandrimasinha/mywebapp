import sqlite3
from flask import Flask, request, jsonify, render_template, g

app = Flask(__name__)
DATABASE = "contacts.db"


def get_db():
    db = getattr(g, "_database", None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db


@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, "_database", None)
    if db is not None:
        db.close()


def init_db():
    with app.app_context():
        db = get_db()
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                address TEXT NOT NULL
            )
            """
        )
        db.commit()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/add", methods=["POST"])
def add_contact():
    data = request.get_json()
    name = data.get("name", "").strip()
    address = data.get("address", "").strip()

    if not name or not address:
        return jsonify({"error": "Name and address are required."}), 400

    db = get_db()
    db.execute("INSERT INTO contacts (name, address) VALUES (?, ?)", (name, address))
    db.commit()
    return jsonify({"message": f"Contact '{name}' added successfully."})


@app.route("/search", methods=["GET"])
def search_contact():
    name = request.args.get("name", "").strip()

    if not name:
        return jsonify({"error": "Name is required for search."}), 400

    db = get_db()
    results = db.execute(
        "SELECT name, address FROM contacts WHERE name LIKE ?", (f"%{name}%",)
    ).fetchall()

    if not results:
        return jsonify({"results": [], "message": "No contacts found."})

    return jsonify({"results": [{"name": r["name"], "address": r["address"]} for r in results]})


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
