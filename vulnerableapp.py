from flask import Flask, request
import sqlite3
import os

app = Flask(__name__)

# ---------------- DB SETUP ----------------
def init_db():
    # Delete old DB (so fresh data every run)
    if os.path.exists("shop.db"):
        os.remove("shop.db")

    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    c.execute("CREATE TABLE users (username TEXT, password TEXT)")
    c.execute("CREATE TABLE reviews (content TEXT)")

    # ALWAYS insert multiple users
    c.execute("INSERT INTO users VALUES ('admin', '123')")
    c.execute("INSERT INTO users VALUES ('user1', 'pass1')")
    c.execute("INSERT INTO users VALUES ('user2', 'pass2')")

    conn.commit()
    conn.close()

init_db()

# ---------------- LOGIN (SQL INJECTION) ----------------
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    # ❌ VULNERABLE QUERY
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    user = c.execute(query).fetchone()

    conn.close()

    if user:
        return "Login Successful (Vulnerable)"
    return "Login Failed"

# ---------------- REVIEWS (XSS) ----------------
@app.route('/reviews', methods=['POST'])
def reviews():
    content = request.form['content']

    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    # Store user input directly
    c.execute("INSERT INTO reviews VALUES (?)", (content,))
    conn.commit()

    data = c.execute("SELECT content FROM reviews").fetchall()
    conn.close()

    # ❌ NO SANITIZATION → XSS
    output = "<h2>All Reviews</h2>"
    for r in data:
        output += f"<p>{r[0]}</p>"

    return output

# ---------------- IDOR ----------------
@app.route('/user')
def user():
    user_id = request.args.get('id')

    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    # ❌ VULNERABLE: Direct access without auth
    data = c.execute(f"SELECT username, password FROM users WHERE rowid={user_id}").fetchone()

    conn.close()

    return f"<h2>User Info:</h2> {data}"

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)