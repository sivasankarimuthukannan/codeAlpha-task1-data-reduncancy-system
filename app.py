from flask import Flask, render_template, request, redirect
import sqlite3
import database

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")


@app.route('/add', methods=["POST"])
def add():

    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users(name,email,phone) VALUES(?,?,?)",
        (name,email,phone)
    )

    conn.commit()
    conn.close()

    return redirect('/view')


@app.route('/view')
def view():

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    data = cursor.fetchall()

    conn.close()

    return render_template("view.html", data=data)


if __name__ == "__main__":
    app.run(debug=True)