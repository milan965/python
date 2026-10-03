import mysql.connector

from flask import Flask


app = Flask(__name__)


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

    connection = get_db_connection()

    connection.close()

    return "MySQL Connected Successfully!"


if __name__ == "__main__":
    app.run(debug=True)