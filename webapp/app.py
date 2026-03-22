from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def db():
    return sqlite3.connect("database.db")

@app.route("/init")
def init():
    conn = db()
    cur = conn.cursor()

    cur.execute("CREATE TABLE IF NOT EXISTS users (id TEXT, calories INT)")
    cur.execute("CREATE TABLE IF NOT EXISTS history (user TEXT, name TEXT, cal INT)")
    cur.execute("CREATE TABLE IF NOT EXISTS foods (name TEXT, cal INT)")

    cur.execute("INSERT INTO foods VALUES ('яблоко', 52)")
    cur.execute("INSERT INTO foods VALUES ('курица', 165)")

    conn.commit()
    return "ok"

@app.route("/user/<id>")
def user(id):
    conn = db()
    cur = conn.cursor()

    cur.execute("SELECT calories FROM users WHERE id=?", (id,))
    row = cur.fetchone()

    if not row:
        cur.execute("INSERT INTO users VALUES (?, ?)", (id, 2000))
        conn.commit()
        return jsonify({"calories": 2000, "history": []})

    cur.execute("SELECT name, cal FROM history WHERE user=?", (id,))
    hist = [{"name": r[0], "calories": r[1]} for r in cur.fetchall()]

    return jsonify({"calories": row[0], "history": hist})

@app.route("/add_food", methods=["POST"])
def add_food():
    d = request.json

    conn = db()
    cur = conn.cursor()

    cur.execute("INSERT INTO history VALUES (?, ?, ?)",
                (d["user_id"], d["name"], d["calories"]))

    cur.execute("UPDATE users SET calories = calories - ? WHERE id=?",
                (d["calories"], d["user_id"]))

    conn.commit()
    return jsonify({"ok": True})

@app.route("/search")
def search():
    q = request.args.get("q")

    conn = db()
    cur = conn.cursor()

    cur.execute("SELECT name, cal FROM foods WHERE name LIKE ?", (f"%{q}%",))
    return jsonify([{"name": r[0], "calories": r[1]} for r in cur.fetchall()])

app.run(port=8000)
