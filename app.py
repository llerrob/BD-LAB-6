import sqlite3
from flask import Flask, request

app = Flask(__name__)
DATABASE = "demo.db"


def connect_db():
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    return db


def setup_database():
    db = connect_db()
    cur = db.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT
        )
    """)

    cur.execute("DELETE FROM users")
    cur.execute("INSERT INTO users (name, email) VALUES ('Max', 'max@example.com')")
    cur.execute("INSERT INTO users (name, email) VALUES ('Anna', 'anna@example.com')")

    db.commit()
    db.close()


@app.route("/")
def main_page():
    return """
    <html>
    <head>
        <style>
            body {
                font-family: Arial, sans-serif;
                background-color: #f0f2f5;
                padding: 40px;
            }
            .box {
                background: #ffffff;
                padding: 25px;
                max-width: 400px;
                border-radius: 6px;
            }
            input {
                width: 100%;
                padding: 8px;
                margin-bottom: 10px;
            }
            button {
                padding: 8px 12px;
                border: none;
                border-radius: 4px;
                cursor: pointer;
            }
            .bad {
                background-color: #c0392b;
                color: white;
            }
            .good {
                background-color: #2980b9;
                color: white;
            }
        </style>
    </head>
    <body>
        <div class="box">
            <h2>Пошук користувача</h2>

            <form action="/bad" method="get">
                <input name="name" placeholder="Ім'я">
                <button class="bad">Вразливий пошук</button>
            </form>

            <form action="/good" method="get">
                <input name="name" placeholder="Ім'я">
                <button class="good">Захищений пошук</button>
            </form>
        </div>
    </body>
    </html>
    """


@app.route("/bad")
def bad_search():
    name = request.args.get("name", "")
    db = connect_db()
    cur = db.cursor()

    sql = f"SELECT * FROM users WHERE name = '{name}'"
    rows = cur.execute(sql).fetchall()

    html = "<h3>Вразлива версія</h3>"
    html += f"<p>SQL: {sql}</p><ul>"

    for user in rows:
        html += f"<li>{user['name']} — {user['email']}</li>"

    html += "</ul>"
    db.close()
    return html


@app.route("/good")
def good_search():
    name = request.args.get("name", "")
    db = connect_db()
    cur = db.cursor()

    sql = "SELECT * FROM users WHERE name = ?"
    rows = cur.execute(sql, (name,)).fetchall()

    html = "<h3>Захищена версія</h3>"
    html += f"<p>SQL: {sql}</p><ul>"

    for user in rows:
        html += f"<li>{user['name']} — {user['email']}</li>"

    html += "</ul>"
    db.close()
    return html


if __name__ == "__main__":
    setup_database()
    app.run(debug=True)
