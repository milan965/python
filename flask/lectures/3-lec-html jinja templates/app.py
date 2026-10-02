from flask import Flask , render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

#record send html
# @app.route("/student")
# def student():
#     return render_template(
#         "student.html",
#         name="Rahul",
#         age=21
#     )

#send multiple record
# @app.route("/student")
# def student():

#     name = "Rahul"
#     age = 21
#     course = "Python Flask"

#     return render_template(
#         "student.html",
#         name=name,
#         age=age,
#         course=course
#     )


#send Dictionary
# @app.route("/student")
# def student():

#     student = {
#         "id": 101,
#         "name": "Rahul",
#         "age": 21,
#         "course": "Flask"
#     }

#     return render_template(
#         "student.html",
#         student=student
#     )


#send list
# @app.route("/students")
# def students():

#     students = [
#         "Rahul",
#         "Amit",
#         "Priya",
#         "Neha"
#     ]

#     return render_template(
#         "students.html",
#         students=students
#     )

#Student List with Dictionary
@app.route("/students")
def students():

    students = [
        {
            "id": 101,
            "name": "Rahul",
            "course": "Python"
        },
        {
            "id": 102,
            "name": "Amit",
            "course": "Flask"
        },
        {
            "id": 103,
            "name": "Priya",
            "course": "Django"
        }
    ]

    return render_template(
        "students.html",
        students=students
    )


if __name__ == "__main__":
    app.run(
        debug=True,
        port=8000
    )