from flask import Flask, request, session
import sqlite3
import os
from markupsafe import escape

app = Flask(__name__)
app.secret_key = "securekey123"   # needed for session

# ---------------- DB SETUP ----------------
def init_db():
    if os.path.exists("shop.db"):
        os.remove("shop.db")

    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    c.execute("CREATE TABLE users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, password TEXT)")
    c.execute("CREATE TABLE reviews (content TEXT)")

    # Sample users
    c.execute("INSERT INTO users (username,password) VALUES ('admin','123')")
    c.execute("INSERT INTO users (username,password) VALUES ('user1','pass1')")
    c.execute("INSERT INTO users (username,password) VALUES ('user2','pass2')")

    conn.commit()
    conn.close()

init_db()

# ---------------- LOGIN (FIXED SQLi) ----------------
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    # ✅ PARAMETERIZED QUERY (SAFE)
    user = c.execute(
        "SELECT id, username FROM users WHERE username=? AND password=?",
        (username, password)
    ).fetchone()

    conn.close()

    if user:
        session['user_id'] = user[0]   # store logged in user
        return f"Login Successful (Secure) - Welcome {user[1]}"
    return "Login Failed"

# ---------------- REVIEWS (FIXED XSS) ----------------
@app.route('/reviews', methods=['POST'])
def reviews():
    content = request.form['content']

    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    c.execute("INSERT INTO reviews VALUES (?)", (content,))
    conn.commit()

    data = c.execute("SELECT content FROM reviews").fetchall()
    conn.close()

    # ✅ ESCAPE OUTPUT (PREVENT XSS)
    output = "<h2>All Reviews</h2>"
    for r in data:
        output += f"<p>{escape(r[0])}</p>"

    return output

# ---------------- IDOR FIX ----------------
@app.route('/user')
def user():
    user_id = request.args.get('id')

    # ❌ If not logged in
    if 'user_id' not in session:
        return "Unauthorized: Please login first"

    # ❌ If accessing other user's data
    if str(session['user_id']) != user_id:
        return "Access Denied"

    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    # ✅ SAFE QUERY
    data = c.execute(
        "SELECT username FROM users WHERE id=?",
        (user_id,)
    ).fetchone()

    conn.close()

    return f"<h2>Your Account:</h2> {data}"

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)