import os
from flask import Flask
import mysql.connector

app = Flask(__name__)

DEFAULT_USERS = [
    (1, "Nguyen Minh Chien"),
    (2, "Tran Thi Binh"),
    (3, "Le Minh Chau"),
]

def render_users(users):
    html = '<meta charset="utf-8"><h1>Danh sach Users mc</h1><ul>'
    for uid, name in users:
        html += f"<li>{uid} - {name}</li>"
    html += "</ul>"
    return html

@app.route("/")
def home():
    db_host = os.getenv("DB_HOST")
    if not db_host:
        return render_users(DEFAULT_USERS)

    try:
        conn = mysql.connector.connect(
            host=db_host,
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", "123456"),
            database=os.getenv("DB_NAME", "app_db"),
            charset="utf8mb4",
            use_unicode=True,
            connection_timeout=3,
        )
        cur = conn.cursor()
        cur.execute("SELECT id, name FROM user")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return render_users(rows)
    except Exception:
        return render_users(DEFAULT_USERS)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)