from flask import Flask, request, redirect
import mysql.connector
import os

app = Flask(__name__)

db_config = {
    "host": os.getenv("DB_HOST"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME"),
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

@app.route("/", methods=["GET", "POST"])
def index():
    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        content = request.form["content"]
        cursor.execute(
            "INSERT INTO notes (content) VALUES (%s)",
            (content,)
        )
        conn.commit()
        return redirect("/")

    cursor.execute("SELECT id, content, created_at FROM notes ORDER BY id DESC")
    notes = cursor.fetchall()

    html = """
    <h1>Notes App</h1>
    <form method="post">
        <input name="content" placeholder="New note" required>
        <button>Add</button>
    </form>
    <ul>
    """
    for note in notes:
        html += f"<li>{note[1]} ({note[2]})</li>"
    html += "</ul>"

    cursor.close()
    conn.close()
    return html

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
