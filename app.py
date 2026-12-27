
from flask import Flask, render_template, request
import random
import sqlite3
import os

app = Flask(__name__)

# Store the database in the directory that Docker will mount as a volume
DB_PATH = "/data/love_calculator.db"


def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS calculations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name1 TEXT NOT NULL,
                name2 TEXT NOT NULL,
                score INTEGER NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
@app.route("/health")
def health():
    return {"status": "healthy"}, 200

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    name1 = ""
    name2 = ""
    message = ""

    if request.method == "POST":
        name1 = request.form["name1"]
        name2 = request.form["name2"]

        result = random.randint(50, 100)

        if result >= 80:
            message = "A match made in heaven! ❤️"
        elif result >= 60:
            message = "There is something special here! 💕"
        else:
            message = "Love takes time! 💗"

        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                """
                INSERT INTO calculations (name1, name2, score, message)
                VALUES (?, ?, ?, ?)
                """,
                (name1, name2, result, message)
            )

    with sqlite3.connect(DB_PATH) as conn:
        history = conn.execute(
            """
            SELECT name1, name2, score, message, created_at
            FROM calculations
            ORDER BY id DESC
            LIMIT 10
            """
        ).fetchall()

    return render_template(
        "index.html",
        result=result,
        name1=name1,
        name2=name2,
        message=message,
        history=history
    )


# Initialize the database when the application starts
init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
