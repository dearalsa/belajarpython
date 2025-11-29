from flask import Flask, render_template, request, redirect, session
from db import get_db
import hashlib

app = Flask(__name__)
app.secret_key = "sabilflasksecretkey" 

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':

        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm = request.form['confirm_password']

        if password != confirm:
            return "Password & Konfirmasi Password tidak cocok!"

        hashed = hash_password(password)

        conn = get_db()
        cur = conn.cursor()

        try:
            cur.execute(
                "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
                (username, email, hashed)
            )
            conn.commit()
        except Exception as e:
            print(e)
            return "Username atau Email sudah digunakan!"
        finally:
            cur.close()
            conn.close()

        return redirect('/login')

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']
        hashed = hash_password(password)

        conn = get_db()
        cur = conn.cursor()

        cur.execute(
            "SELECT id, username, password FROM users WHERE email = %s",
            (email,)
        )
        user = cur.fetchone()

        cur.close()
        conn.close()

        if not user:
            return "Email tidak ditemukan!"

        if hashed != user[2]:
            return "Password salah!"

        session['user_id'] = user[0]
        session['username'] = user[1]

        return "Login Berhasil! Selamat datang " + user[1]

    return render_template('login.html')

@app.route('/')
def home():
    return "Halo, aplikasi Flask kamu sudah berjalan!"

if __name__ == "__main__":
    app.run(debug=True)
