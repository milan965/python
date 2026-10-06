import os
import mysql.connector

from flask import Flask
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for

from werkzeug.utils import secure_filename


app = Flask(__name__)


app.config["UPLOAD_FOLDER"] = "static/uploads"


def get_db_connection():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin",
        database="flask_student_management"
    )

    return connection


@app.route("/")
def home():

    return "Flask + MySQL"


@app.route("/add-student", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        course = request.form.get("course")
        gender = request.form.get("gender")
        hobbies = request.form.getlist("hobby")
        hobby = ", ".join(hobbies)
        city = request.form.get("city")
        image = request.files.get("image")
        image_name = None

        if image and image.filename:

            image_name = secure_filename(image.filename)

            image.save(
                os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    image_name
                )
            )

        connection = get_db_connection()

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO students(name,email,course,gender, hobby, city,image) VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (name,email,course,gender,hobby, city, image_name))

        connection.commit()

        cursor.close()
        connection.close()

        return redirect("/students")

    return render_template("add_student.html")

import math

@app.route("/students")
def students():
    search = request.args.get("search", "")
    
    page = request.args.get("page", 1, type=int)

    per_page = 2

    offset = (page - 1) * per_page

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    
    if search:

        search_value = "%" + search + "%"

        # Total students
        cursor.execute("""
            SELECT COUNT(*) AS total
            FROM students
            WHERE name LIKE %s
               OR email LIKE %s
               OR course LIKE %s
               OR gender LIKE %s
               OR hobby LIKE %s
               OR city LIKE %s
        """, (
            search_value,
            search_value,
            search_value,
            search_value,
            search_value,
            search_value
        ))

        total = cursor.fetchone()["total"]

        # Students for current page
        cursor.execute("""
            SELECT *
            FROM students
            WHERE name LIKE %s
               OR email LIKE %s
               OR course LIKE %s
               OR gender LIKE %s
               OR hobby LIKE %s
               OR city LIKE %s
            LIMIT %s OFFSET %s
        """, (
            search_value,
            search_value,
            search_value,
            search_value,
            search_value,
            search_value,
            per_page,
            offset
        ))

    else:
        cursor.execute("""SELECT COUNT(*) AS total FROM students""")

        total = cursor.fetchone()["total"]

        cursor.execute("""SELECT * FROM students LIMIT %s OFFSET %s""", (
            per_page,
            offset
        ))

    students = cursor.fetchall()

    cursor.close()
    connection.close()

    # Total pages
    total_pages = math.ceil(total / per_page)

    return render_template(
        "students.html",
        students=students,
        search=search,
        page=page,
        total_pages=total_pages
    )


@app.route("/delete-student/<int:id>")
def delete_student(id):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT image FROM students WHERE id = %s",(id,))

    student = cursor.fetchone()

    #Image file delete
    if student and student["image"]:
        image_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            student["image"]
        )

        if os.path.exists(image_path):
            os.remove(image_path)

    #Database student delete
    cursor.execute("DELETE FROM students WHERE id = %s",(id,))

    connection.commit()

    cursor.close()
    connection.close()

    return redirect("/students")


@app.route("/edit-student/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    # Get existing student
    cursor.execute(
        "SELECT * FROM students WHERE id = %s",
        (id,)
    )

    student = cursor.fetchone()

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        course = request.form.get("course")
        gender = request.form.get("gender")
        hobbies = request.form.getlist("hobby")
        hobby = ", ".join(hobbies)
        city = request.form.get("city")

        # New image
        image = request.files.get("image")

        if image and image.filename:

            if student["image"]:

                old_image_path = os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    student["image"]
                )

                if os.path.exists(old_image_path):
                    os.remove(old_image_path)

           

            image_name = secure_filename(image.filename)

            image.save(
                os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    image_name
                )
            )

        else:
            image_name = student["image"]


        cursor.execute("""UPDATE students SET name = %s, email = %s, course = %s, gender = %s, hobby = %s, city = %s, image = %s WHERE id = %s """, (name,email,course,gender,hobby,city,image_name,id))

        connection.commit()

        cursor.close()
        connection.close()

        return redirect("/students")

    cursor.close()
    connection.close()

    return render_template(
        "edit_student.html",
        student=student
    )


if __name__ == "__main__":
    app.run(debug=True)