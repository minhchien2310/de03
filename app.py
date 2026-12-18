import os
from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def home():
    try:
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST", "db"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", "123456"),
            database=os.getenv("DB_NAME", "app_db")
        )
        cur = conn.cursor()
        cur.execute("SELECT id, name FROM user")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        html = "<h1>Danh sach Users</h1><ul>"
        for r in rows:
            html += f"<li>{r[0]} - {r[1]}</li>"
        html += "</ul>"
        return html
    except Exception as e:
        return f"<h1>App Running - Version 1</h1><p>DB note: {e}</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)