import sqlite3

from flask import Flask
from flask import render_template
from flask import request
from flask import redirect


app = Flask(__name__)


def get_db_connection():

    connection = sqlite3.connect("students.db")

    connection.row_factory = sqlite3.Row

    return connection


def create_table():

    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


@app.route('/')
def home():
    return render_template('index.html')

@app.route("/add-student", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        course = request.form.get("course")

        connection = get_db_connection()

        connection.execute("""
            INSERT INTO students
            (name, email, course)
            VALUES (?, ?, ?)
        """, (name, email, course))

        connection.commit()
        connection.close()

        return redirect("/")

    return render_template("add_student.html")


@app.route("/students")
def students():

    search = request.args.get("search")

    connection = get_db_connection()

    if search:

        students = connection.execute("""
            SELECT * FROM students
            WHERE name LIKE ?
            OR email LIKE ?
            OR course LIKE ?
        """, (
            "%" + search + "%",
            "%" + search + "%",
            "%" + search + "%"
        )).fetchall()

    else:

        students = connection.execute(
            "SELECT * FROM students"
        ).fetchall()

    connection.close()

    return render_template(
        "students.html",
        students=students,
        search=search
    )

#delete students
@app.route("/delete-student/<int:id>")
def delete_student(id):

    connection = get_db_connection()

    connection.execute(
        "DELETE FROM students WHERE id = ?",(id,)
    )

    connection.commit()
    connection.close()

    return redirect("/")

#update student
@app.route("/edit-student/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    connection = get_db_connection()

    student = connection.execute("SELECT * FROM students WHERE id = ?",(id,)
    ).fetchone()

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        course = request.form.get("course")

        connection.execute("""
            UPDATE students
            SET name = ?, email = ?, course = ?
            WHERE id = ?
        """, (name, email, course, id))

        connection.commit()
        connection.close()

        return redirect("/")

    connection.close()

    return render_template(
        "edit_student.html",
        student=student
    )


if __name__ == "__main__":

    create_table()

    app.run(
        debug=True,
        port=8000
    )